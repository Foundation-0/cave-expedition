#!/bin/bash
# compact one-line trace: tr.sh term1 [term2 ...]
python3 -I - "$@" <<'PY'
import sys; sys.path.insert(0,'$WORK/work')
import trace as T
r=T.trace(sys.argv[1:])
print(' & '.join(sys.argv[1:]),'| board',r['board_n'],f"({r['board_first']}..{r['board_last']})",'| reasoning-files',r['reasoning'],'| saved',r['saved_files'],[x[0][:34] for x in r['saved_top'][:4]],'| scratch',r['scratch'],'| cave-main',r['cave_main'],'| public',r['public_main'],[x[0] for x in r['public_repos'][:4]])
PY
