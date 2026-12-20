# Architecture

Single process, no daemon, no database.

1. parse arguments
2. read input
3. do the work
4. print or write the result
5. exit

Failure before step 3 leaves nothing behind.
