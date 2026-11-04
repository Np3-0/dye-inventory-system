from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget, QLabel
from gui_elements.DataCarousel import DataCarousel
from utils.get_data import get_dye_id_from_info

class OrderPopup(QWidget):
    def __init__(self, data, parent=None):
        super().__init__(parent, Qt.WindowType.Window)
        self.data = data
        
        self.indexes = [0, 0]
        self.vals = [0, 0]
        self.current_reagent = self.data['steps'][self.indexes[0]]['reagents'][self.indexes[1]]
        self.setWindowTitle("Order Information")
        self.resize(550, 500)
        self.main_layout = QVBoxLayout(self)
        self.carousel = DataCarousel(data)
        self.main_layout.addWidget(self.carousel)
        
        self.correct_layout = QHBoxLayout()
        self.correct_text = QLabel(f"Correct: {self.vals[0]}", alignment=Qt.AlignmentFlag.AlignHCenter)
        self.wrong_text = QLabel(f"Incorrect: {self.vals[1]}", alignment=Qt.AlignmentFlag.AlignHCenter)
        self.correct_layout.addWidget(self.correct_text)
        self.correct_layout.addWidget(self.wrong_text)
        self.main_layout.addLayout(self.correct_layout)
        
        self.update_highlight()
        
    def set_indexes(self, page, row):
        self.indexes = [page, row]
        self.current_reagent = self.data['steps'][page]['reagents'][row]
        self.update_highlight()
        
    
    def update_highlight(self):
        self.carousel.set_pos(*self.indexes)
        
    def check_dye(self, dye_info):
        correct_ids = get_dye_id_from_info(
            self.current_reagent['marker'],
            self.current_reagent['dye'],
            self.current_reagent['box'],
        )
        found_id = dye_info['id']
        steps = self.data['steps']
        page, row = self.indexes
        
        is_correct = found_id in correct_ids
        self.vals[0 if is_correct else 1] += 1
        self.carousel.set_status(self.indexes[0], self.indexes[1], is_correct)
        
        self.correct_text.setText(f"Correct: {self.vals[0]}")
        self.wrong_text.setText(f"Incorrect: {self.vals[1]}")
        
        # fix indexes in case it goes out of bounds
        if row + 1 < len(steps[page]['reagents']):
            row += 1
        elif page + 1 < len(steps):
            page += 1
            row = 0
        else:
            print("All done!")
            # add going to 3rd screen eventually
            return
        self.set_indexes(page, row)