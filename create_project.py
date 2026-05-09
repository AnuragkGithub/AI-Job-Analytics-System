import shutil

PROJECT_NAME = "job-analytics-finetune"
shutil.make_archive(PROJECT_NAME, "zip", PROJECT_NAME)
print("ZIP created:", PROJECT_NAME + ".zip")
