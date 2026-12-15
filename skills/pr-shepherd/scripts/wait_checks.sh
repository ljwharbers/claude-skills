#!/usr/bin/env bash
# Wait until all CI checks on a PR finish; run it in the background so nobody burns tokens polling.
# Usage: wait_checks.sh <pr> [owner/repo] [interval_s=90] [timeout_s=25200]
# Exit: 0 all passed/skipped, 1 something failed or was cancelled, 2 timeout,
#       3 PR head is behind the branch (GitHub dropped the push event), 4 no checks ever appeared.
set -uo pipefail

pr=${1:?usage: wait_checks.sh <pr> [owner/repo] [interval_s] [timeout_s]}
repo=${2:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}
interval=${3:-90}
timeout=${4:-25200}
start=$(date +%s)

info=$(gh pr view "$pr" -R "$repo" --json state,headRefOid,headRefName,headRepositoryOwner,headRepository \
  -q '[.state, .headRefOid, .headRefName, .headRepositoryOwner.login, .headRepository.name] | @tsv')
IFS=$'\t' read -r state pr_sha branch head_owner head_repo <<<"$info"
branch_sha=""
if [[ $state == OPEN ]]; then
  branch_sha=$(gh api "repos/$head_owner/$head_repo/branches/$branch" --jq .commit.sha 2>/dev/null) || branch_sha=""
fi
if [[ $branch_sha =~ ^[0-9a-f]{40}$ && $branch_sha != "$pr_sha" ]]; then
  echo "STALE_HEAD pr=$repo#$pr pr_head=${pr_sha:0:7} branch=${branch_sha:0:7}"
  echo "GitHub likely dropped the push event: push 'git commit --allow-empty' to the branch to fire synchronize."
  exit 3
fi
echo "Waiting on $repo#$pr head ${pr_sha:0:7} ($branch), every ${interval}s, timeout ${timeout}s"

empty_rounds=0
while :; do
  json=$(gh pr checks "$pr" -R "$repo" --json name,bucket,link 2>/dev/null || true)
  [[ -z $json ]] && json='[]'
  n=$(jq length <<<"$json")
  pending=$(jq '[.[] | select(.bucket == "pending")] | length' <<<"$json")
  if (( n == 0 )); then
    empty_rounds=$((empty_rounds + 1))
    if (( empty_rounds * interval >= 900 )); then echo "NO_CHECKS after 15 min"; exit 4; fi
  elif (( pending == 0 )); then
    break
  fi
  if (( $(date +%s) - start >= timeout )); then
    echo "TIMEOUT with $pending pending:"
    jq -r '.[] | select(.bucket == "pending") | "  \(.name)  \(.link)"' <<<"$json"
    exit 2
  fi
  sleep "$interval"
done

jq -r 'group_by(.bucket) | map("\(.[0].bucket)=\(length)") | join(" ")' <<<"$json" | sed 's/^/SUMMARY /'
bad=$(jq '[.[] | select(.bucket == "fail" or .bucket == "cancel")] | length' <<<"$json")
if (( bad > 0 )); then
  jq -r '.[] | select(.bucket == "fail" or .bucket == "cancel") | "\(.bucket | ascii_upcase)  \(.name)  \(.link)"' <<<"$json"
  exit 1
fi
echo "ALL_GREEN"
