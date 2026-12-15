---
name: pr-shepherd
description: Use when asked to look after GitHub pull requests until they are done — "check PRs", "mark them ready", "wait for the review and address it", "make sure CI is green", "merge when everything is green", "monitor the automated review", or after opening a PR in a repo where the user wants follow-through. Covers marking ready, getting the claude[bot] PR review (and re-triggering it), running a medium-effort /code-review in a subagent when nobody has reviewed the PR, replying to and resolving review threads, telling CI flakes from real failures, rerunning failed jobs, and merging with a merge commit — across one PR or all open PRs, one subagent per PR. Built for the IntGenomicsLab repos (lrsomatic, lrsomatic_report, lrsinglecell, lasco/scphasedcn, ggmethylation) and nf-core/modules, but works on any repo with gh.
---

# PR shepherd

Takes PRs from "open" to "merged" (or to a clear question for the user). The built-in `/ship` and
`/steward` never merge and only start when the user types them; this skill exists because the
user's usual request is "address the review, get CI green, merge".

Scripts (run with bash, both read-only):
- `scripts/wait_checks.sh <pr> [owner/repo] [interval_s] [timeout_s]` — blocks until every check is
  done. Exit 0 green, 1 failed/cancelled (prints names + job links), 2 timeout, 3 stale PR head,
  4 no checks appeared. **Run it with `run_in_background: true`** and wait for the notification;
  never write your own `until gh pr checks …` loop and never poll by hand.
- `scripts/pr_status.sh <pr> [owner/repo]` — draft/mergeable state, whether the claude[bot] review
  covers the head commit, whether the repo has a Claude review workflow (`REVIEW_WORKFLOW`), reviews
  by anyone but the author and earlier pr-shepherd self-reviews (`REVIEWS`), an `UNREVIEWED` line when
  nobody has reviewed it, and every review thread (OPEN/resolved/outdated, root comment id, replied).

## Authority

- **Merge only when the user asked for it** in this request ("merge when green") or a standing
  preference in memory covers this repo (e.g. ggmethylation: merge the PRs you opened). Otherwise stop
  at "ready to merge" and report.
- Never merge into `main`/`master` outside a release flow, never force-push, never `--admin` past
  branch protection. lrsinglecell: PRs into `main` must come from `dev` or `patch`.
- Ask before: cancelling a run (`gh run cancel` is blocked in auto mode — wait for timeout, then
  rerun), closing a PR, or changing CI workflow files.
- Stop and report instead of guessing when a review point is a design decision, needs data the
  user owns, or a check can't be made green.
- PRs authored by someone else (lab members, forks): review, comment and rerun CI, but push to
  their branch only if the user says so; from a fork it also needs "allow edits by maintainers".
- Work in a worktree on the PR's head branch (`gh pr checkout N` inside it); the user's own
  checkout doesn't need to be on that branch.

## Loop per PR

1. **State.** `pr_status.sh N`. If draft and the user said to mark ready: `gh pr ready N`.
2. **Review bot.** The claude-review workflow fires only on opened / reopened / ready_for_review or an
   `@claude review` comment. It skips drafts and does **not** re-review on push. If `BOT_REVIEW` is
   `none` or `stale` and a fresh review is wanted, post `gh pr comment N --body "@claude review"`.
   Review takes ~3–10 min; the `review` check shows up in `wait_checks.sh`.
3. **Wait.** `wait_checks.sh N` in the background.
4. **Read the result.**
   - A green `review` check proves nothing — confirm claude[bot] actually posted (`pr_status.sh`).
   - Red `review` after ~0.3 s with `num_turns: 1`, cost 0 = dead `CLAUDE_CODE_OAUTH_TOKEN`; tell the user.
   - Red with `error_max_turns` = big PR hit `--max-turns`; re-trigger once is safe.
   - **Cancelled `review`** with "Canceling since a higher priority waiting request" = it self-cancelled
     after posting; the review is there, don't re-run (duplicates).
   - Read a failing job: `gh run view <run> --log-failed | tail -200` or
     `gh api repos/O/R/actions/jobs/<job>/logs | tail -300`.
4a. **Nobody reviewed it → review it yourself.** Every PR gets at least one review before merging.
   If `pr_status.sh` prints `UNREVIEWED` and either `REVIEW_WORKFLOW none`, or the bot was asked
   (`@claude review`, PR not a draft) and still hasn't posted once its `review` check finished (or
   after ~15 min with no `review` check at all), run the built-in review in a subagent:
   - `Agent` with `effort: "medium"` (the user asked for medium), brief: "In a checkout of <repo>, invoke
     the `code-review` skill with args `medium <PR number> --comment` so findings are posted as
     inline PR comments. Report each finding (file:line, one line) and whether it was posted."
     The subagent posts via the user's `gh` account. Never `max` or `ultra` unless the user asks.
   - When it returns, post the marker so later runs don't review the same commit again:
     `gh pr comment N --body "<!-- pr-shepherd:reviewed sha=<full head sha> -->Reviewed with /code-review (medium) at <short sha>: <k> findings."`
   - Its findings are threads now: handle them in step 6 like any other review. If it found
     nothing, that still counts as the review.
   - A PR already reviewed by a human, another bot, or a shepherd marker for an earlier commit does
     not need a new self-review unless the later commits changed substantially (new files or logic,
     not just review fixes).
5. **Flake or real?** Rerun once (`gh run rerun <run> --failed`, only after the run has finished)
   before debugging when the log shows a known flake:
   - nf-test docker shard hanging to the 6 h timeout; `short read … unexpected EOF` / exit 125 on
     quay.io pulls; runner "lost communication with the server".
   - lrsomatic: Clair3 model download from `bio8.cs.hku.hk` timing out (grep the log for `bio8`; a
     snapshot diff from a run where the pipeline itself failed is meaningless).
   - lrsinglecell: `BUSTOOLS_TCC` OOM (exit 137) on 16 GB runners.
   - A second identical failure is real: fix it.
6. **Address review comments.** For each OPEN thread: fix in a commit (or decide it doesn't apply),
   then reply in the thread saying what changed (commit SHA) or why not. Push, then post
   `@claude review` again if the changes were substantive.
   - Reply: `gh api -X POST repos/O/R/pulls/N/comments/<root_id>/replies -f body=...`.
   - `gh api` returns `Server Error` (500) ~1 in 4 times and **sometimes posts anyway**. Before any
     retry, re-run `pr_status.sh` and only reply to threads still `replied=no`. Afterwards check each
     thread has exactly one reply from you.
   - `gh pr edit --body-file` fails silently on lrsomatic (Projects-classic GraphQL error): PATCH
     `repos/O/R/pulls/N` with a JSON `{"body": ...}` file instead, then re-read the body.
   - Keep code comments to one short line; evidence and reasoning go in the reply / PR body.
7. **Stale head.** If checks never start for your new commit, `wait_checks.sh` exits 3 (PR head ≠
   branch head): GitHub dropped the push. Push `git commit --allow-empty -m "ci: retrigger"`.
8. **Merge** when: all checks pass (skips are fine), at least one review exists (claude[bot] covering
   the head commit, a human/other reviewer, or a step-4a self-review) and `UNREVIEWED` is gone, every
   thread is resolved or replied to, `mergeable=MERGEABLE`, and the user authorised merging.
   `gh pr merge N --merge` (merge commit, keep the branch unless the repo deletes it). Then confirm
   `gh pr view N --json state,mergeCommit`.

## Many PRs

- One subagent per PR, briefed with this skill's name, the PR number/repo, and the merge authority.
  Mechanical CI babysitting: Sonnet or Opus medium; substantive review fixes: Opus high.
- Start 2–3 at a time, not all at once (the user's 5-hour usage window); a subagent that is only
  waiting on CI should sit on a background `wait_checks.sh`, not poll.
- If PRs touch the same files, merge them one by one in dependency order and rebase the rest
  (`gh api -X PUT repos/O/R/pulls/N/update-branch`, or merge the base in) before their final CI round.

## Report

Per PR: final state (merged with SHA / ready, waiting on user / blocked), what was changed for which
review point, which failures were treated as flakes and rerun, and anything the user must decide.
