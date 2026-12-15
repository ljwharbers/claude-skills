#!/usr/bin/env bash
# One-shot review state of a PR: draft/mergeable, whether the claude[bot] review covers the head commit,
# and every review thread with resolved/replied status (use it before re-posting a reply that 500'd).
# Usage: pr_status.sh <pr> [owner/repo] [bot_login=claude]
set -uo pipefail

pr=${1:?usage: pr_status.sh <pr> [owner/repo] [bot_login]}
repo=${2:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}
bot=${3:-claude}
owner=${repo%/*}; name=${repo#*/}

gh pr view "$pr" -R "$repo" --json title,isDraft,mergeable,mergeStateStatus,reviewDecision,baseRefName,headRefName,commits \
  -q '"PR #'"$pr"' \(.title)\n  \(.headRefName) -> \(.baseRefName)  draft=\(.isDraft) mergeable=\(.mergeable) state=\(.mergeStateStatus) decision=\(.reviewDecision // "none")\n  head \(.commits[-1].oid[0:7]) committed \(.commits[-1].committedDate)"'
head_date=$(gh pr view "$pr" -R "$repo" --json commits -q '.commits[-1].committedDate')

# Latest bot activity: top-level comments, reviews and inline comments.
last_bot=$( {
  gh api --paginate "repos/$repo/issues/$pr/comments" --jq ".[] | select(.user.login == \"$bot[bot]\" or .user.login == \"$bot\") | .created_at"
  gh api --paginate "repos/$repo/pulls/$pr/reviews" --jq ".[] | select(.user.login == \"$bot[bot]\" or .user.login == \"$bot\") | .submitted_at"
  gh api --paginate "repos/$repo/pulls/$pr/comments" --jq ".[] | select(.user.login == \"$bot[bot]\" or .user.login == \"$bot\") | .created_at"
} 2>/dev/null | sort | tail -1)
if [[ -z $last_bot ]]; then
  echo "BOT_REVIEW none from $bot[bot] (draft PRs are skipped; trigger with an '@claude review' comment)"
elif [[ $last_bot < $head_date ]]; then
  echo "BOT_REVIEW stale: last $bot activity $last_bot is before the head commit (push does not re-trigger it)"
else
  echo "BOT_REVIEW current: last $bot activity $last_bot"
fi

# Review threads. replied=yes when someone other than the thread's opener commented last.
gh api graphql -F owner="$owner" -F name="$name" -F n="$pr" -f query='
query($owner:String!,$name:String!,$n:Int!){repository(owner:$owner,name:$name){pullRequest(number:$n){
  reviewThreads(first:100){nodes{isResolved isOutdated comments(first:50){nodes{databaseId author{login} path line body}}}}}}}' \
  --jq '.data.repository.pullRequest.reviewThreads.nodes as $t
    | "THREADS total=\($t | length) unresolved=\([$t[] | select(.isResolved | not)] | length)",
      ($t[] | .comments.nodes as $c
        | "  [\(if .isResolved then "resolved" elif .isOutdated then "outdated" else "OPEN" end)] root=\($c[0].databaseId) \($c[0].path):\($c[0].line // "-") by \($c[0].author.login) replies=\(($c | length) - 1) replied=\(if ($c | length) > 1 and $c[-1].author.login != $c[0].author.login then "yes" else "no" end)\n      \($c[0].body | gsub("\\s+"; " ") | .[0:140])")'
