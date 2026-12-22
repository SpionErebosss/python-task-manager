from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QComboBox, QVBoxLayout, QHBoxLayout, QCheckBox
import database


def ButtonPress():
    prio = combobox.currentText()
    if len(aufgabeEingabe.text()) < 1:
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
    table.item(items, 3).setText("Fertig")
    id = table.item(items, 4).text()
    database.UpdateWorkProgress(str("Fertig"), id)

def ShowOnlyOpenJobs():
    if ShowOnlyOpenJobsCheckbox.isChecked():
        TableRow = table.rowCount()
        table.clear()
        for c in range(TableRow):
            table.removeRow(0)

        output = database.ShowOnlyOpenJobsDEF()

        for i in range(len(output)):
            TableRow = table.rowCount()
            table.insertRow(TableRow)
            table.setItem(TableRow, 0, QTableWidgetItem(str(output[i][0])))
            table.setItem(TableRow, 1, QTableWidgetItem(str(output[i][1])))
            table.setItem(TableRow, 2, QTableWidgetItem(str(output[i][2])))
            table.setItem(TableRow, 3, QTableWidgetItem(str(output[i][3])))
            table.setItem(TableRow, 4, QTableWidgetItem(str(output[i][4])))
    else:
        TableRow = table.rowCount()
        table.clear()
        for c in range(TableRow):
            table.removeRow(0)

        data = database.load()
        for i in range(len(data)):
            TableRow = table.rowCount()
            table.insertRow(TableRow)
            table.setItem(TableRow, 0, QTableWidgetItem(str(data[i][0])))
            table.setItem(TableRow, 1, QTableWidgetItem(str(data[i][1])))
            table.setItem(TableRow, 2, QTableWidgetItem(str(data[i][2])))
            table.setItem(TableRow, 3, QTableWidgetItem(data[i][3]))
            table.setItem(TableRow, 4, QTableWidgetItem(str(data[i][4])))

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


layout = QVBoxLayout()

try:
    data = database.load()
    for i in range(len(data)):
        TableRow = table.rowCount()
        table.insertRow(TableRow)
        table.setItem(TableRow, 0, QTableWidgetItem(str(data[i][0])))
        table.setItem(TableRow, 1, QTableWidgetItem(str(data[i][1])))
        table.setItem(TableRow, 2, QTableWidgetItem(str(data[i][2])))
        table.setItem(TableRow, 3, QTableWidgetItem(data[i][3]))

        table.setItem(TableRow, 4, QTableWidgetItem(str(data[i][4])))
        
except database.sqlite3.OperationalError, IndexError:
    pass

database.createTable()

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