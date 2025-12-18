import csv

with open("csv_file.csv", "w", encoding="utf-8", newline="") as f:
    f.write("Имя,Возраст,Город,Должность\n")
    f.write("Анна,28,Москва,Разработчик\n")
    f.write("Борис,35,Санкт-Петербург,Менеджер\n")
    f.write("Светлана,29,Екатеринбург,Дизайнер\n")
    f.write("Дмитрий,40,Новосибирск,Разработчик\n")

salary_map = {
    "Разработчик": 120000,
    "Менеджер": 100000,
    "Дизайнер": 90000
}

with open("csv_file.csv", encoding="utf-8") as infile, \
     open("employees_with_salary.csv", "w", encoding="utf-8", newline="") as outfile:

    lines = infile.readlines()
    outfile.write("Имя,Возраст,Город,Должность,Зарплата\n")
    for line in lines[1:]:
        line = line.strip()  
        if not line: 
            continue
        
        parts = line.split(",")
    
        if len(parts) != 4:
            print(f"Пропущена некорректная строка: {line}")
            continue 

        name = parts[0].strip()
        age = parts[1].strip()
        city = parts[2].strip()
        position = parts[3].strip()

        salary = salary_map.get(position, 0)

        outfile.write(f"{name},{age},{city},{position},{salary}\n")