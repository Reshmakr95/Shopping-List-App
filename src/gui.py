from PySide6.QtWidgets import QApplication, QLabel, QMainWindow, QVBoxLayout, QWidget,QPushButton, QLineEdit, QListWidget, QComboBox, QTreeWidget, QTreeWidgetItem
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shopping App")
        self.resize(700, 700)
        
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        self.add_button = QPushButton("Add item")
        layout.addWidget(self.add_button)
        self.setCentralWidget(central_widget)
        
        self.category_box =QComboBox()
        self.category_box.addItems(["Fruits and Vegetables", "Canned products", "Milk and meat substitutes", "Frozen foods", "Drinks", "Snacks", "Other"])
        self.category_box.currentIndexChanged.connect(self.focus_text_box)
        layout.addWidget(self.category_box)        
        
        self.text_box = QLineEdit()
        layout.addWidget(self.text_box)
        # self.text_box.hide()
        self.add_button.clicked.connect(self.show_text_box)
        
        # self.QListWidget = QListWidget()
        # layout.addWidget(self.QListWidget)
        # self.text_box.returnPressed.connect(self.add_item)
        # self.QListWidget.itemClicked.connect(self.cross_out_item)
        
        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderHidden(True)
        layout.addWidget(self.tree_widget)
        
        self.categories = {}
        for name in ["Fruits and Vegetables", "Canned products", "Milk and meat substitutes", "Frozen foods", "Drinks", "Snacks", "Other"]:
            parent = QTreeWidgetItem([name])
            self.tree_widget.addTopLevelItem(parent)
            self.categories[name] = parent
            font = QFont()
            font.setBold(False)
            font.setUnderline(True)
            font.setPointSize(12)
            font.setStyleHint(QFont.SansSerif)
            parent.setFont(0, font)
            parent.setTextAlignment(0,  Qt.AlignHCenter)  
        self.text_box.returnPressed.connect(self.add_item)
        self.tree_widget.itemClicked.connect(self.cross_out_item)
                
    def show_text_box(self):
        self.text_box.show()
        self.text_box.setFocus()
        
    def add_item(self):
        item = self.text_box.text().strip()
        if item:
            self.text_box.setFocus()
            category = self.category_box.currentText()
            child = QTreeWidgetItem([item])
            self.categories[category].addChild(child)
                
            self.text_box.clear()
            # self.text_box.hide()
    
    def cross_out_item(self, item):
        if item.parent() is not None:  # Ensure it's a child item, not a category
            font = item.font(0)
            font.setStrikeOut(not font.strikeOut())
            item.setFont(0, font)
    
    def focus_text_box(self):
        self.text_box.setFocus()
        
        