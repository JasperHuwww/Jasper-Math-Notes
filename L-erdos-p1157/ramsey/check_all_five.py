"""Run the two coefficient tests and the separate regression checks."""
from pathlib import Path
from subprocess import run
from sys import executable


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    for name in ('check_eight_direct.py', 'check_tree_budget.py', 'check_joint_rate.py',
                 'check_star_returns.py', 'check_rate_witnesses.py'):
        print(name, flush=True)
        run([executable, '-B', str(here / name)], cwd=here, check=True)
