from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QComboBox, QVBoxLayout, QHBoxLayout, QCheckBox, QAbstractItemView
import database

def FillTable(output): 
    for i in range(len(output)):
        TableRow = table.rowCount()
        table.insertRow(TableRow)
        table.setItem(TableRow, 0, QTableWidgetItem(str(output[i][0])))
        table.setItem(TableRow, 1, QTableWidgetItem(str(output[i][1])))
        table.setItem(TableRow, 2, QTableWidgetItem(str(output[i][2])))
        table.setItem(TableRow, 3, QTableWidgetItem(str(output[i][3])))
        table.setItem(TableRow, 4, QTableWidgetItem(str(output[i][4])))

def ButtonPress():
    prio = combobox.currentText()
    if len(aufgabeEingabe.text().strip()) < 1 or len(TitleEingabe.text().strip()) < 1 :
        return None

    TableRow = table.rowCount()
    table.insertRow(TableRow)
    table.setItem(TableRow, 0, QTableWidgetItem(str(TitleEingabe.text())))
    table.setItem(TableRow, 1, QTableWidgetItem(str(aufgabeEingabe.text())))
    table.setItem(TableRow, 2, QTableWidgetItem(str(prio)))
    table.setItem(TableRow, 3, QTableWidgetItem("InArbeit"))

    table.setItem(TableRow, 4, QTableWidgetItem(str(database.save(str(TitleEingabe.text()), str(aufgabeEingabe.text()), str(prio), "InArbeit"))))

    combobox.setCurrentIndex(0)
    aufgabeEingabe.clear()

def ItemDeleter():
    items = table.currentRow()
    selected = table.selectedItems()
    if len(selected) < 1:
        print("Wäle ein item")
    else:
        idsearch = table.item(items, 4).text()
        table.removeRow(items)
        database.deletion(idsearch)
        

def WorkFinishedButton():
    items = table.currentRow()
    selected = table.selectedItems()
    if len(selected) < 1:
        print("Wäle ein item")
        return
    id = table.item(items, 4).text()
    database.UpdateWorkProgress(str("Fertig"), id)
    ShowOnlyOpenJobs()

def ShowOnlyOpenJobs():
    if ShowOnlyOpenJobsCheckbox.isChecked():

        output = database.ShowOnlyOpenJobsDEF()
        
        
    else:
        
        output = database.load()
    startFillTable(output)

def startFillTable(data):
    table.setRowCount(0)
    FillTable(data)


app = QApplication([])
window = QWidget()
button = QPushButton("Save", window)
delButton = QPushButton("Delete", window)
TitleEingabe = QLineEdit(window)
TitleLabel = QLabel("Title", window)
aufgabeEingabe = QLineEdit(window)
aufgabenLabel = QLabel("Aufgabe", window)
table = QTableWidget(0, 5, window)
priorityLabel = QLabel("Priority", window)
combobox = QComboBox(window)
combobox.addItems(["Niedrig", "Mittel", "Hoch"])
hauptLayout = QHBoxLayout()
FinishButton = QPushButton("Finish", window)
ShowOnlyOpenJobsCheckbox = QCheckBox("ShowOnlyOpenJobs", window)

table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
layout = QVBoxLayout()

database.createTable()

try:
    data = database.load()
    FillTable(data)
        
except database.sqlite3.OperationalError:
    pass


table.setHorizontalHeaderLabels(["Title", "Aufgabe", "Priority", "Status", "ID"])

table.setColumnWidth(0, 200)
table.setColumnWidth(1, 200)
table.setColumnWidth(2, 200)
table.setColumnWidth(3, 200)
table.setColumnWidth(4, 100)

button.clicked.connect(ButtonPress)
delButton.clicked.connect(ItemDeleter)
FinishButton.clicked.connect(WorkFinishedButton)
ShowOnlyOpenJobsCheckbox.stateChanged.connect(ShowOnlyOpenJobs)

window.resize(800, 600)
window.setWindowTitle("AufgabenTracker")

hauptLayout.addLayout(layout)
layout.addWidget(TitleLabel)
layout.addWidget(TitleEingabe)
layout.addWidget(aufgabenLabel)
layout.addWidget(aufgabeEingabe)
layout.addWidget(priorityLabel)
layout.addWidget(combobox)
layout.addWidget(button)
layout.addWidget(delButton)
layout.addWidget(FinishButton)
layout.addWidget(ShowOnlyOpenJobsCheckbox)

hauptLayout.addWidget(table)

layout.addStretch()

window.setLayout(hauptLayout)

hauptLayout.setStretch(0, 1)
hauptLayout.setStretch(1, 3)


window.show()
app.exec()