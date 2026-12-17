# Eyes — click to run

## GitHub way (click only)
1. Open your shelf repo: https://github.com/snowphamtom/snowphamtom.github.io
2. Upload / commit the contents of this zip into the repo root
   (.github/workflows/eyes.yml, eyes/, sources/)
   - In GitHub: Add file -> Upload files -> drag folders in -> Commit
3. Click the Actions tab
4. Click "eyes" on the left
5. Click "Run workflow" -> green "Run workflow" button
6. Wait for green check. It commits sources/index.json itself.
7. After that it also runs daily on schedule.

Result, public and searchable:
  https://raw.githubusercontent.com/snowphamtom/snowphamtom.github.io/main/sources/index.json

Meta AI reads that raw index. No login, no token, no password.

## Local command way (same code)
  python eyes/fetch_youtube.py
  python eyes/merge_index.py
  git add sources/ && git commit -m "eyes: update sources index" && git push

## Pinterest
Add board URLs to sources/pinterest_boards.txt, commit, Run workflow again.
Or drop Pinterest data export in Drive outbox for full pin indexing.
Workflow does not log in to Pinterest and does not scrape behind login.
