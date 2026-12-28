import csv

def empty_csv_files():
    with open("task_table.csv", "w", encoding="utf-8") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["Название задачи", "Отведено на задачу (в минутах)"])

    with open("time_air.csv", "w", encoding="utf-8") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["HEUIAUOLO"])

    with open("set_time,csv", "w", encoding="utf-8") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["NONSENSE"])k