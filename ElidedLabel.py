from PySide6.QtWidgets import QLabel
from PySide6.QtGui import QPainter, QFontMetrics
from PySide6.QtCore import Qt, QRect

class ElidedLabel(QLabel):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setWordWrap(True)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(self.palette().color(self.foregroundRole()))
        fm = QFontMetrics(self.font())
        rect = self.contentsRect()
        text = self.text()

        # Draw line by line until the bottom of the widget
        y = 0
        line_spacing = fm.lineSpacing()
        for line in text.splitlines():
            # Wrap line to fit widget width
            words = line.split(' ')
            current_line = ""
            for word in words:
                test_line = current_line + (' ' if current_line else '') + word
                if fm.horizontalAdvance(test_line) > rect.width():
                    elided = fm.elidedText(current_line, Qt.ElideRight, rect.width())
                    if y + line_spacing > rect.height() - line_spacing:
                        painter.drawText(QRect(0, y, rect.width(), line_spacing), Qt.TextSingleLine, "…")
                        return
                    painter.drawText(QRect(0, y, rect.width(), line_spacing), Qt.TextSingleLine, elided)
                    y += line_spacing
                    current_line = word
                else:
                    current_line = test_line

            # Draw the last part of the line
            if y + line_spacing > rect.height():
                painter.drawText(QRect(0, y, rect.width(), line_spacing), Qt.TextSingleLine, "…")
                return
            elided = fm.elidedText(current_line, Qt.ElideRight, rect.width())
            painter.drawText(QRect(0, y, rect.width(), line_spacing), Qt.TextSingleLine, elided)
            y += line_spacing
