import sys
import csv


FILE_NAME = 'values.csv'
COLUMNS = ['СТ1','КУ1','СТ2','КУ2','СТ3','КУ3','СТ4','КУ4','СТ5','КУ5','СТ6','КУ6']

def file_is_obj():
    '''Пытемся открыть файл, если ловим ошибку
    то считаем, что файл не существует'''
    try:
        f = open(FILE_NAME,encoding='utf-8')
        f.close()
        return True
    except:
        return False

def create_columns():
    with open(FILE_NAME,'w',encoding='utf8',newline='') as file:
        wr_obj = csv.writer(file)
        wr_obj.writerow(COLUMNS)

def add_values(values):
    with open(FILE_NAME,'a',encoding='utf8',newline='') as file:
        wr_obj = csv.writer(file)
        wr_obj.writerow(values)

def is_valid_string(s):
    try:
        s = s.split()
        vals = list(map(int,s))
        if len(vals) != 12:
            return False
        return True
    except:
        return False
    

def ask_values():
    '''Запос пользователя пока тот не ввеедет корретный спсиок чисел'''
    
    while True:
        s = input('Введите строку со значениями СТ И КУ >> ')
        try:
            if is_valid_string(s) is False:
                print('Некорректный ввод')
                continue
                
            lst = list(map(int, s.split()))
            break
        except:
            print('Некорректный ввод')
            continue
    return lst

def get_means():
    '''Считываем файл,
    Отбрасываем заголовки
    через try преобразовываем числа в int
    проходимся по всем записям и считаем текущее среднее, пока не посчитаем всё
    '''
    
    with open(FILE_NAME, 'r',encoding='utf-8') as file:
        csv_list = list(csv.reader(file)) 
        if len(csv_list) == 1:
            print('Данных о настройке нет!')
        tottal = []
        for line in csv_list[:1]:

            try:
                int_nums = list(map(int,line))
                if tottal == []:
                    tottal = int_nums
         
                for idx, n1, n2 in enumerate(zip(tottal,int_nums)):
                    tottal[idx] = int((n1+n2)/2 + 0.5)
    
                return tottal    
            except:
                print('Ошибка преобразования чисел в int')
                return
        

def main():
    if file_is_obj() is False: # ФАЙЛ НЕ СУЩЕСТВУЕТ
        create_columns()

    '''Главный цикл'''
    while True:
        ask_list = ask_values() # ТИП INT
        add_values(ask_list)

        print('Текущее средние значения:\n')
        print(COLUMNS)
        mean_values = list(map(str,get_means()))
        
        for val in mean_values:
            print(val.rjust(3),end = '')
        
        

if __name__ == '__main__':
    main()
        