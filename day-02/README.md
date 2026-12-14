# Day 2: Split and set the bar

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day2.png)

> How: open Day 2 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day2.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Train rows teach, test rows are the exam
- Never train on the test rows
- A model must beat the simple baseline

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-mlops-llmops` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-mlops-llmops.git` (first time only), then `%cd cbc-internship-mlops-llmops` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-02` (it is fine if it is already there).
3. Make the file `day-02/split_baseline.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-02/split_baseline.py`. Colab: start a new cell with the line `%%writefile day-02/split_baseline.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-02/split_baseline.py`. Colab: `!python day-02/split_baseline.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day2.png`.
6. Finish `day-02/README.md`: 3 short lines (what you built, what it printed, one thing you learned). Save the screenshot in the same folder as `output_day2.png` and add the line `![output](output_day2.png)`.
7. Save it on GitHub: `git add .` then `git commit -m "Day 2: Split and set the bar"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
8. Open https://github.com/<your-username>/cbc-internship-mlops-llmops/tree/main/day-02 and check your files are there. Copy that address, paste it in the Day 2 box below and press Send. Day 3 opens at once.
9. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-mlops-llmops` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Split the your practice shop data and measure the baseline every model must beat.

## Run
```
python day-02/split_baseline.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
