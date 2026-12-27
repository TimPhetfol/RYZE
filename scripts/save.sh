#!/usr/bin/env bash
# Save this run's data to main without conflicts. Each run writes its own uniquely named files,
# so rebasing never conflicts. RESULTS.md is rebuilt from all data and is never merged.
git config user.name "ryze-paper-test"
git config user.email "ryze-paper-test@users.noreply.github.com"
git checkout -q -- RESULTS.md 2>/dev/null || true   # rebuilt below; an edited copy blocks the rebase
git add data
git diff --cached --quiet || git commit -q -m "paper-test data"
for i in 1 2 3 4 5 6; do
  git fetch -q origin main
  git rebase -q origin/main || { git rebase --abort; sleep 10; continue; }
  python -m ryze.summarize > /dev/null
  git add RESULTS.md
  made_results=0
  if ! git diff --cached --quiet; then git commit -q -m "update results"; made_results=1; fi
  if git push -q origin HEAD:main; then echo "saved"; exit 0; fi
  [ "$made_results" = 1 ] && git reset -q --hard HEAD~1
  sleep $((RANDOM % 15 + 5))
done
echo "could not save after retries" >&2
exit 1
