#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from random import shuffle
from PyQt5.QtWidgets import QGroupBox,QApplication,QWidget,QPushButton,QLabel,QVBoxLayout,QRadioButton,QHBoxLayout,QButtonGroup
from random import randint
class Question ():
    def __init__(self,question,right_answer,wrong1,wrong2,wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
def next_question():
    # main_win.cur_question += 1
    # if main_win.cur_question == len(question_list):
    #     main_win.cur_question = 0
    main_win.total +=1
    cur_question = randint(0,len(question_list)-1)
    question = question_list[cur_question]
    ask(question)
def show_result():
    RadioGroupBox.hide()
    grop.show()
    otvet.setText('Следующий вопрос')
def show_question():
    RadioGroup.setExclusive(False)
    one.setChecked(False)
    two.setChecked(False)
    three.setChecked(False)
    chetire.setChecked(False)
    RadioGroup.setExclusive(True)
    grop.hide()
    RadioGroupBox.show()
    otvet.setText('Ответить')
def start_test():
    if otvet.text()== "Ответить":
        check_answer()
    else:
        next_question()
def ask(q:Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    what.setText(q.question)
    pravot.setText(q.right_answer)
    show_question()
def check_answer():

    if answers[0].isChecked():
        prav.setText('Правильно')
        show_result()
        main_win.score +=1
    
    elif answers[1].isChecked() or answers [2].isChecked() or answers [3].isChecked():
        prav.setText('Неправильно')
        show_result()
    print('Всего вопросов:',main_win.total)
    print('Правильных ответов:',main_win.score)
    print('Рейтинг:',main_win.score/main_win.total * 100)






app =QApplication([])
main_win = QWidget()
main_win.cur_question = -1
main_win.score = 0
main_win.total = 0
main_win.setWindowTitle ('Memory Card')
what = QLabel('Два')
what.setStyleSheet('font-size: 25px; color: red')
one = QRadioButton ('1')
one.setStyleSheet('font-size: 18px;color:green')
two = QRadioButton ('2')
two.setStyleSheet('font-size: 18px;color:green')
three = QRadioButton ('3')
three.setStyleSheet('font-size: 18px;color:green')
chetire = QRadioButton('4')
chetire.setStyleSheet('font-size: 18px;color:green')
otvet = QPushButton('Ответить')
answers = [one,two,three,chetire]
v_line1 = QVBoxLayout()
v_line2 = QVBoxLayout()
h_line = QHBoxLayout()
v_line1.addWidget(one)
v_line2.addWidget(two)
v_line1.addWidget(three)
v_line2.addWidget(chetire)
h_line.addLayout(v_line1)
h_line.addLayout(v_line2)
RadioGroup = QButtonGroup()
RadioGroup.addButton(one)
RadioGroup.addButton(two)
RadioGroup.addButton(three)
RadioGroup.addButton(chetire)

RadioGroupBox = QGroupBox('Варианты')
grop = QGroupBox('Результат теста')
prav = QLabel('Правильно/Неправильно')
pravot = QLabel('Правильный ответ')
v_line4 = QVBoxLayout()
v_line4.addWidget(prav)
v_line4.addWidget(pravot)
grop.setLayout(v_line4)

RadioGroupBox.setLayout(h_line)
v_line3 =QVBoxLayout()
v_line3.addWidget(what,alignment = Qt.AlignCenter)
v_line3.addWidget(RadioGroupBox)
v_line3.addWidget(grop)
v_line3.addWidget(otvet)
main_win.setLayout(v_line3)
grop.hide()


question1 = Question("12+9","21","122","12","23")
# ask(question1)
question2 = Question("11+22","33","22","11","21212121")
question3 = Question("Кто лучше","утка","динозавр","орел","кощке")
question4 = Question("Пипетка","Да","Нет","Yes","No")
question5 = Question("Лучший крокодил",'Черный кот ','Белый','большой','крутой')
question6 = Question("Громкость","12",'66','23','56')
question7 = Question("Ядерная бомба"," да",'нет','Физика','Кузькина мать')
question8 = Question("Яма",'глубокая',"Дорога","Я мы","большая")
question9 = Question("Матве","й",'что','черви','укол')
question10 =Question("кощка","Лучший","топ 2","4",'бобр')
question11 = Question('Сфера на которую выделяется меньше всего средств из федерального бюджета',"Спорт и СМИ",'Образование','Национальная оборона','Содержание аппарата управления')
question12 = Question('Сфера на которую тратиться больше всего средств из федерального бюджета','Национальная оборона','Образование','Спорт и СМИ','Здравоохранение')
question13 = Question('Имеют ли цыгане особые права в России относительно других слоев населения','Нет','Да','Имеют меньшие права по сравнение с другими слоями населения','Живут хуже из за соблюдения своих традиций которые не дееспособны в современном устройстве')
question14 = Question('Преобладающее население в России','Русские','Буряты','Татары','Башкиры')
question15 = Question('Лучший время по рождаемости в России','2014-2016','2020-2025','2000-2010','2010-2014')
question_list = []
question_list.append(question1)
question_list.append(question2)
question_list.append(question3)
question_list.append(question4)
question_list.append(question5)
question_list.append(question6)
question_list.append(question7)
question_list.append(question8)
question_list.append(question9)
question_list.append(question10)
question_list.append(question11)
question_list.append(question12)
question_list.append(question13)
question_list.append(question14)
question_list.append(question15)
otvet.clicked.connect(start_test)
next_question()
main_win.show()
app.exec_()