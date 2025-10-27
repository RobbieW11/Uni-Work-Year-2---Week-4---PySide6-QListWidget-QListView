import sys
from PySide6.QtWidgets import QApplication, QListView, QWidget, QVBoxLayout, QLineEdit, QPushButton, QHBoxLayout, QMessageBox, QListWidget, QStyledItemDelegate, QLabel
from PySide6.QtCore import Qt, QAbstractListModel, QModelIndex, QSize
from PySide6.QtGui import QPainter


# Basic Barebones Version

#app = QApplication([])

#window = QWidget()
#layout = QVBoxLayout()

#list_widget = QListWidget()

# Adding Multiple Items
#rooms = [f"Room {i}" for i in range(1, 101)]

#list_widget.addItems(rooms)

#layout.addWidget(list_widget)

#window.setLayout(layout)
#window.show()
#app.exec()

# Responds to Clicks & Double Clicks

#class ListApp(QWidget):
    #def __init__(self):
        #super().__init__()
        #self.setWindowTitle("QListWidget Example")
        #self.resize(300, 400)

        #self.layout = QVBoxLayout()

        #self.list_widget = QListWidget()
        #self.layout.addWidget(self.list_widget)

        #self.setLayout(self.layout)
        #rooms = [f"Room {i}" for i in range(1, 101)]

        #self.list_widget.addItems(rooms)

        #self.list_widget.itemClicked.connect(self.on_item_clicked)

        #self.list_widget.itemDoubleClicked.connect( self.on_item_double_clicked
#)
    #def on_item_clicked( self , item):
        #hitItems = self.list_widget.selectedItems()
        #if hitItems is not None:
            #print(f"Clicked on: {hitItems[0].text()}")
    #end def

    #def on_item_double_clicked(self, item):
        #hitItems = self.list_widget.selectedItems()
        #if hitItems is not None:
            #print(f"Double-clicked on: {hitItems[0].text()}")
#€nd class

#if __name__ == "__main__":
    #app = QApplication(sys.argv)
    #window = ListApp()
    #window.show()
    #sys.exit(app.exec())

# Doesn't Work, QStringListModel doesn't work

#class ListViewExample(QWidget):
    #def __init__(self):
        #super().__init__()

        # Set the Window Title & Size
        #self.setWindowTitle("QListView Example")
        #self.resize(300, 200)

        # Create a Vertical Layout
        #layout = QVBoxLayout()

        # Create a QListView
        #self.list_view = QListWidget()

        # Create a List of Items
        #items = ["Item 1", "Item 2", "Item 3", "Item 4", "Item 5"]

        # Create a QStringListModel to Hold the List Items
        #self.model = QStringListModel()
        #self.model.setStringList(items)

        # Set the Model for the QListView
        #self.list_view.setModel(self.model)

        # Add the QListView to the Layout
        #layout.addWidget(self.list_view)

        # Set the Layout for the Main Widget
        #self.setLayout(layout)

#if __name__ == "__main__":
    #app = QApplication(sys.argv)
    #window = ListViewExample()
    #window.show()
    #sys.exit(app.exec())

# Custom Models

#class CustomListModel(QAbstractListModel):
    #def __init__(self, data):
        #super().__init__()
        #self._data = data

    #def rowCount(self, /, parent = None):
        #return len(self._data)

    #def data(self, index, role=Qt.DisplayRole):
        #if role == Qt.DisplayRole:
            #return self._data[index.row()]["name"]
        #return None

    #def flags(self, index):
        #return Qt.ItemIsEnabled | Qt.ItemIsSelectable

# Main Application Widget

#class ListViewExample(QWidget):
    #def __init__(self):
        #super().__init__()

        #self.setWindowTitle("Custom QListView Example")
        #self.resize(300,200)
        #layout = QVBoxLayout()

        # Create a QListView
        #self.list_view = QListView()

        # Sample Data: A List of Dictionaries
        #self.data = [
            #{"name": "Alice", "age": 30},
            #{"name": "Bob", "age": 25},
            #{"name": "Charlie", "age": 35},
            #{"name": "Diana", "age": 28}
        #]

        # Create the Custom Model
        #self.model = CustomListModel(self.data)

        # Set the Model for the QListView
        #self.list_view.clicked.connect(self.on_item_clicked)

        # Connect the Clicked Signal to the Slot Method
        #self.list_view.clicked.connect(self.on_item_clicked)

        # Add the QListView to the Layout
        #layout.addWidget(self.list_view)

        # Set the Layout for the Main Widget
        #self.setLayout(layout)

    #def on_item_clicked(self, index: QModelIndex):
        #if index.isValid():
            # Get the Selected Item DAta
            #item_data = self.model._data[index.row()]
            #name = item_data["name"]
            #age = item_data["age"]

            # Show a Message Box with the Item Details
            #QMessageBox.information(self, "Item Clicked", f"Name: {name}\n Age: {age}")

#if __name__ == "__main__":
    #app = QApplication(sys.argv)
    #window = ListViewExample()
    #window.show()
    #sys.exit(app.exec())

# Custom Delegates

# Custom Model

class CustomListModel(QAbstractListModel):
    def __init__(self, data):
        super().__init__()
        self._data = data

    def rowCount(self, parent=None):
        return len(self._data)

    def data(self, index, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            return self._data[index.row()]["name"]
        return None

# Custom Delegate

class CustomItemDelegate(QStyledItemDelegate):
    def createEditor(self, parent, option, index):
        # Optionally, create an editor for editing items
        editor = QLabel(parent)
        editor.setAlignment(Qt.AlignLeft)
        return editor

    def paint(self, painter, option, index):
        # Custom painting of the item
        painter.save()
        painter.setRenderHint(QPainter.Antialiasing)

# Custom item background color based on index
        if index.row() % 2 == 0:
            painter.fillRect(option.rect, Qt.lightGray)
            # Light gray for even rows
        else:
            painter.fillRect(option.rect, Qt.white)
            # White for odd rows

            # Draw the item text
            text = index.data()
            painter.drawText(option.rect, Qt.AlignLeft|Qt.AlignVCenter,text)

            painter.restore()

    def sizeHint(self, option, index):
        # Return the size hint for the item
        return QSize(200, 40)  # Custom size for the items

# Main Application Widget
class ListViewExample(QWidget):
    def __init__(self):
        super().__init__()

        # Set the window title and size
        self.setWindowTitle("Custom Cell View in QListView Example")
        self.resize(300, 200)

        # Create a vertical layout
        layout = QVBoxLayout()

        # Create a QListView
        self.list_view = QListView()

        # Sample data: a list of dictionaries
        self.data = [
            {"name": "Alice"},
            {"name": "Bob"},
            {"name": "Charlie"},
            {"name": "Diana"}
        ]

        # Create the custom model
        self.model = CustomListModel(self.data)

        # Set the model for the QListView
        self.list_view.setModel(self.model)

        # Set the custom delegate for the QListView
        self.list_view.setItemDelegate(CustomItemDelegate())

        # Add the QListView to the layout
        layout.addWidget(self.list_view)

        # Set the layout for the main widget
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ListViewExample()
    window.show()
    sys.exit(app.exec())