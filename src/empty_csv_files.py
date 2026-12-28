import csv

def empty_csv_files():
    with open("task_table.csv", ) as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["Название задачи", "Отведено на задачу (в минутах)"])

    with open("time_air.csv",encoding="ut "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["HEUIAUOLO"])

    with open("set_encoding="uttime.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["NONSENSE"])