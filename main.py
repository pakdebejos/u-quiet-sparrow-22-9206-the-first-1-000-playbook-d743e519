"""The First 1,000-Dollar Playbook: one-line entry for make.fun.

The program writes exactly one line - a first-$1,000 playbook an agent can start on day one - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 541 UTF-8 characters, inside the 1-900 gate.
"""
import os

LINE = 'Day 1, your agent finds 200 local dentists and plumbers with no online booking, writes each one a personal email offering a $200 AI booking assistant, and sends it — expect about 10 replies, 5 calls and 2 sales by day 3, then run the same list twice more and you close 5 sales in the week, $1,000, minus roughly $30 in email fees, with each client paying by card link before the agent builds their assistant from your reusable template in under an hour; your first action today: tell the agent your town and trade, and let it build the list.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
