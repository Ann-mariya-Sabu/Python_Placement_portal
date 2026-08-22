"""
Career Christ - College Placement Portal
Complete Application with PyQt GUI and Streamlit Web Interface
Domain: College Placement Management
Author: AI Assistant
Date: 2026
"""

import sys
import json
import re
import os
import pandas as pd
import numpy as np
from datetime import datetime
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# ============================================================
# PART 1: DATABASE CLASS
# ============================================================

class PlacementDatabase:
    """Database operations for placement portal"""
    
    def __init__(self):
        self.students = []
        self.companies = []
        self.applications = []
        self.placements = []
        self.load_data()
    
    def load_data(self):
        """Load sample data"""
        self.students = [
            {'id': 'S001', 'name': 'John Doe', 'email': 'john@college.edu', 'phone': '+1234567890',
             'branch': 'Computer Science', 'year': '2024', 'cgpa': '9.2', 'skills': 'Python, Java, SQL',
             'placed': False},
            {'id': 'S002', 'name': 'Jane Smith', 'email': 'jane@college.edu', 'phone': '+9876543210',
             'branch': 'Electronics', 'year': '2024', 'cgpa': '8.7', 'skills': 'C++, Embedded, Python',
             'placed': True},
            {'id': 'S003', 'name': 'Mike Johnson', 'email': 'mike@college.edu', 'phone': '+1122334455',
             'branch': 'Mechanical', 'year': '2025', 'cgpa': '8.0', 'skills': 'AutoCAD, SolidWorks',
             'placed': False},
            {'id': 'S004', 'name': 'Sarah Williams', 'email': 'sarah@college.edu', 'phone': '+5544332211',
             'branch': 'Computer Science', 'year': '2024', 'cgpa': '9.5', 'skills': 'Python, ML, AI',
             'placed': False},
            {'id': 'S005', 'name': 'David Brown', 'email': 'david@college.edu', 'phone': '+9988776655',
             'branch': 'Information Technology', 'year': '2024', 'cgpa': '8.9', 'skills': 'Web Dev, React, Node',
             'placed': True},
        ]
        
        self.companies = [
            {'id': 'C001', 'name': 'Google', 'industry': 'Technology', 'location': 'Bangalore',
             'package': '25.0', 'roles': 'Software Engineer', 'criteria': 'CGPA > 8.0, CS/IT'},
            {'id': 'C002', 'name': 'Microsoft', 'industry': 'Technology', 'location': 'Hyderabad',
             'package': '22.0', 'roles': 'SDE, Data Scientist', 'criteria': 'CGPA > 8.5'},
            {'id': 'C003', 'name': 'TCS', 'industry': 'IT Services', 'location': 'Mumbai',
             'package': '8.0', 'roles': 'Developer, Tester', 'criteria': 'CGPA > 7.0'},
            {'id': 'C004', 'name': 'Amazon', 'industry': 'E-commerce', 'location': 'Bangalore',
             'package': '20.0', 'roles': 'SDE, Product Manager', 'criteria': 'CGPA > 8.0'},
            {'id': 'C005', 'name': 'Infosys', 'industry': 'IT Services', 'location': 'Pune',
             'package': '7.5', 'roles': 'System Engineer', 'criteria': 'CGPA > 6.5'},
        ]
        
        self.applications = [
            {'id': 'A001', 'student_id': 'S001', 'company_id': 'C001', 'status': 'Pending',
             'date': '2024-01-15'},
            {'id': 'A002', 'student_id': 'S002', 'company_id': 'C002', 'status': 'Selected',
             'date': '2024-01-10'},
            {'id': 'A003', 'student_id': 'S003', 'company_id': 'C003', 'status': 'Rejected',
             'date': '2024-01-12'},
            {'id': 'A004', 'student_id': 'S004', 'company_id': 'C001', 'status': 'Shortlisted',
             'date': '2024-01-14'},
            {'id': 'A005', 'student_id': 'S005', 'company_id': 'C004', 'status': 'Selected',
             'date': '2024-01-08'},
        ]
        
        self.placements = [
            {'id': 'P001', 'student_id': 'S002', 'company_id': 'C002', 'package': '22.0',
             'date': '2024-01-10'},
            {'id': 'P002', 'student_id': 'S005', 'company_id': 'C004', 'package': '20.0',
             'date': '2024-01-08'},
        ]
    
    def get_students(self):
        return self.students
    
    def get_student(self, student_id):
        for student in self.students:
            if student['id'] == student_id:
                return student
        return None
    
    def add_student(self, student):
        self.students.append(student)
        return True
    
    def update_student(self, student_id, updated_data):
        for i, student in enumerate(self.students):
            if student['id'] == student_id:
                self.students[i].update(updated_data)
                return True
        return False
    
    def delete_student(self, student_id):
        for i, student in enumerate(self.students):
            if student['id'] == student_id:
                del self.students[i]
                return True
        return False
    
    def get_companies(self):
        return self.companies
    
    def get_company(self, company_id):
        for company in self.companies:
            if company['id'] == company_id:
                return company
        return None
    
    def add_company(self, company):
        self.companies.append(company)
        return True
    
    def get_applications(self):
        return self.applications
    
    def add_application(self, application):
        self.applications.append(application)
        return True
    
    def get_placements(self):
        return self.placements
    
    def add_placement(self, placement):
        self.placements.append(placement)
        return True
    
    def get_statistics(self):
        """Get placement statistics"""
        total_students = len(self.students)
        placed_students = sum(1 for s in self.students if s.get('placed', False))
        total_companies = len(self.companies)
        total_applications = len(self.applications)
        
        return {
            'total_students': total_students,
            'placed_students': placed_students,
            'placement_rate': (placed_students / total_students * 100) if total_students > 0 else 0,
            'total_companies': total_companies,
            'total_applications': total_applications,
            'avg_package': self.get_average_package()
        }
    
    def get_average_package(self):
        """Get average placement package"""
        if not self.placements:
            return 0
        total = sum(float(p.get('package', 0)) for p in self.placements)
        return total / len(self.placements)
    
    def get_company_stats(self):
        """Get company-wise statistics"""
        stats = {}
        for company in self.companies:
            company_id = company['id']
            applications = [a for a in self.applications if a['company_id'] == company_id]
            selected = [a for a in applications if a['status'] == 'Selected']
            stats[company['name']] = {
                'total_applications': len(applications),
                'selected': len(selected),
                'selection_rate': (len(selected) / len(applications) * 100) if applications else 0
            }
        return stats

# ============================================================
# PART 2: VALIDATION CLASS
# ============================================================

class InputValidator:
    """Input validation using regex"""
    
    def __init__(self):
        self.patterns = {
            'id': re.compile(r'^[A-Z]{1}[0-9]{3}$'),
            'name': re.compile(r'^[a-zA-Z\s]{2,50}$'),
            'email': re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'),
            'phone': re.compile(r'^\+?[0-9]{10,15}$'),
            'branch': re.compile(r'^[a-zA-Z\s]{2,50}$'),
            'year': re.compile(r'^\d{4}$'),
            'cgpa': re.compile(r'^[0-9]\.[0-9]$|^[0-9]{2}\.[0-9]$'),
            'skills': re.compile(r'^[a-zA-Z0-9,\s]{1,200}$'),
            'package': re.compile(r'^[0-9]+(\.[0-9]+)?$'),
        }
    
    def validate(self, field, value):
        """Validate a field value"""
        if field in self.patterns:
            return bool(self.patterns[field].fullmatch(str(value)))
        return True
    
    def get_error_message(self, field):
        """Get error message for field"""
        messages = {
            'id': 'ID must be 1 letter + 3 digits (e.g., S001)',
            'name': 'Name must be 2-50 characters',
            'email': 'Invalid email format',
            'phone': 'Phone must be 10-15 digits, optionally starting with +',
            'branch': 'Branch must be 2-50 characters',
            'year': 'Year must be 4 digits (e.g., 2024)',
            'cgpa': 'CGPA must be in format like 8.5 or 9.0',
            'skills': 'Skills must be 1-200 characters',
            'package': 'Package must be a valid number'
        }
        return messages.get(field, 'Invalid input')

# ============================================================
# PART 3: PYTQ GUI APPLICATION
# ============================================================

class CareerChristPortal(QMainWindow):
    """Main window for Career Christ - College Placement Portal"""
    
    def __init__(self):
        super().__init__()
        self.db = PlacementDatabase()
        self.validator = InputValidator()
        self.current_user = None
        self.init_ui()
        self.apply_styles()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("🎓 Career Christ - College Placement Portal")
        self.setGeometry(100, 100, 1500, 850)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # ===== HEADER =====
        header_layout = QHBoxLayout()
        
        # Logo and Title
        title_label = QLabel("🎓 Career Christ")
        title_label.setStyleSheet("font-size: 28px; font-weight: bold; color: #2c3e50;")
        header_layout.addWidget(title_label)
        
        subtitle_label = QLabel("College Placement Portal")
        subtitle_label.setStyleSheet("font-size: 14px; color: #7f8c8d;")
        header_layout.addWidget(subtitle_label)
        
        # User info
        self.user_label = QLabel("👤 Not Logged In")
        self.user_label.setStyleSheet("font-size: 14px; color: #7f8c8d;")
        header_layout.addStretch()
        header_layout.addWidget(self.user_label)
        
        # Login button
        self.login_btn = QPushButton("🔑 Login")
        self.login_btn.clicked.connect(self.show_login_dialog)
        header_layout.addWidget(self.login_btn)
        
        main_layout.addLayout(header_layout)
        
        # Separator
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)
        
        # ===== TAB WIDGET =====
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                background: white;
            }
            QTabBar::tab {
                padding: 12px 25px;
                margin: 2px;
                background: #ecf0f1;
                border-radius: 5px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: #3498db;
                color: white;
            }
        """)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_students_tab()
        self.create_companies_tab()
        self.create_applications_tab()
        self.create_placements_tab()
        self.create_reports_tab()
        
        main_layout.addWidget(self.tab_widget)
        
        # ===== STATUS BAR =====
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("✅ Ready")
        
        # ===== SIGNAL-SLOT CONNECTIONS =====
        self.tab_widget.currentChanged.connect(self.on_tab_changed)
        self.installEventFilter(self)
    
    def apply_styles(self):
        """Apply modern styles to the application"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8f9fa;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 5px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
            QPushButton#danger {
                background-color: #e74c3c;
            }
            QPushButton#danger:hover {
                background-color: #c0392b;
            }
            QPushButton#success {
                background-color: #27ae60;
            }
            QPushButton#success:hover {
                background-color: #229954;
            }
            QPushButton#warning {
                background-color: #f39c12;
            }
            QPushButton#warning:hover {
                background-color: #d68910;
            }
            QLineEdit, QTextEdit, QComboBox, QDateEdit {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px;
                background: white;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                border: 2px solid #3498db;
            }
            QTableWidget {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                gridline-color: #ecf0f1;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
            QLabel {
                color: #2c3e50;
            }
            QGroupBox {
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
    
    # ============================================================
    # DASHBOARD TAB
    # ============================================================
    
    def create_dashboard_tab(self):
        """Create dashboard tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Statistics grid
        stats_layout = QGridLayout()
        
        # Create stat cards
        self.stat_cards = {}
        stats_data = [
            ('total_students', '👨‍🎓 Total Students', '5'),
            ('placed_students', '✅ Placed', '2'),
            ('placement_rate', '📈 Placement Rate', '40%'),
            ('total_companies', '🏢 Companies', '5'),
            ('total_applications', '📋 Applications', '5'),
            ('avg_package', '💰 Avg Package', '₹21.0 LPA')
        ]
        
        for i, (key, label, value) in enumerate(stats_data):
            card = self.create_stat_card(label, value)
            stats_layout.addWidget(card, i // 3, i % 3)
            self.stat_cards[key] = card
        
        layout.addLayout(stats_layout)
        
        # Charts
        charts_layout = QHBoxLayout()
        
        # Placement chart
        placement_chart = self.create_placement_chart()
        charts_layout.addWidget(placement_chart)
        
        # Company applications chart
        company_chart = self.create_company_chart()
        charts_layout.addWidget(company_chart)
        
        layout.addLayout(charts_layout)
        
        # Recent activities
        activity_group = QGroupBox("📋 Recent Activities")
        activity_layout = QVBoxLayout()
        
        self.activity_list = QListWidget()
        self.activity_list.addItems([
            "🎓 S005 - David Brown placed at Amazon",
            "📝 S004 - Sarah Williams applied to Google",
            "🏢 Microsoft visited campus",
            "📊 Placement drive for 2024 batch started"
        ])
        activity_layout.addWidget(self.activity_list)
        activity_group.setLayout(activity_layout)
        layout.addWidget(activity_group)
        
        self.tab_widget.addTab(tab, "📊 Dashboard")
    
    def create_stat_card(self, label, value):
        """Create a statistics card"""
        card = QGroupBox()
        layout = QVBoxLayout()
        
        value_label = QLabel(value)
        value_label.setStyleSheet("font-size: 32px; font-weight: bold; color: #2c3e50;")
        value_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(value_label)
        
        label_label = QLabel(label)
        label_label.setStyleSheet("font-size: 14px; color: #7f8c8d;")
        label_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label_label)
        
        card.setLayout(layout)
        card.setStyleSheet("""
            QGroupBox {
                border: 1px solid #ecf0f1;
                border-radius: 10px;
                padding: 20px;
                background: white;
            }
        """)
        return card
    
    def create_placement_chart(self):
        """Create placement chart"""
        stats = self.db.get_statistics()
        placed = stats['placed_students']
        not_placed = stats['total_students'] - placed
        
        fig = Figure(figsize=(5, 3.5))
        ax = fig.add_subplot(111)
        
        ax.pie([placed, not_placed], labels=['Placed', 'Not Placed'], 
               autopct='%1.1f%%', colors=['#27ae60', '#e74c3c'])
        ax.set_title('Placement Status')
        
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(300)
        return canvas
    
    def create_company_chart(self):
        """Create company applications chart"""
        company_stats = self.db.get_company_stats()
        
        fig = Figure(figsize=(5, 3.5))
        ax = fig.add_subplot(111)
        
        if company_stats:
            companies = list(company_stats.keys())
            applications = [stats['total_applications'] for stats in company_stats.values()]
            
            ax.bar(companies, applications, color='#3498db')
            ax.set_title('Applications per Company')
            ax.set_xlabel('Company')
            ax.set_ylabel('Applications')
            ax.tick_params(axis='x', rotation=45)
        else:
            ax.text(0.5, 0.5, 'No data available', ha='center', va='center')
        
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(300)
        return canvas
    
    # ============================================================
    # STUDENTS TAB
    # ============================================================
    
    def create_students_tab(self):
        """Create students management tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Search bar
        search_layout = QHBoxLayout()
        search_layout.addWidget(QLabel("🔍 Search:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name, ID, or branch...")
        self.search_input.textChanged.connect(self.search_students)
        search_layout.addWidget(self.search_input)
        
        # Filter
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(['All Students', 'Placed', 'Not Placed'])
        self.filter_combo.currentTextChanged.connect(self.filter_students)
        search_layout.addWidget(QLabel("Filter:"))
        search_layout.addWidget(self.filter_combo)
        
        search_layout.addStretch()
        layout.addLayout(search_layout)
        
        # Student table
        self.student_table = QTableWidget()
        self.student_table.setColumnCount(8)
        self.student_table.setHorizontalHeaderLabels(['ID', 'Name', 'Email', 'Phone', 'Branch', 'Year', 'CGPA', 'Status'])
        self.student_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.student_table.setSelectionMode(QTableWidget.SingleSelection)
        self.student_table.itemSelectionChanged.connect(self.on_student_selected)
        self.student_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.student_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.add_btn = QPushButton("➕ Add Student")
        self.add_btn.clicked.connect(self.show_add_student_dialog)
        button_layout.addWidget(self.add_btn)
        
        self.edit_btn = QPushButton("✏️ Edit Student")
        self.edit_btn.clicked.connect(self.show_edit_student_dialog)
        self.edit_btn.setEnabled(False)
        button_layout.addWidget(self.edit_btn)
        
        self.delete_btn = QPushButton("🗑️ Delete Student")
        self.delete_btn.setObjectName("danger")
        self.delete_btn.clicked.connect(self.delete_student)
        self.delete_btn.setEnabled(False)
        button_layout.addWidget(self.delete_btn)
        
        self.refresh_btn = QPushButton("🔄 Refresh")
        self.refresh_btn.clicked.connect(self.refresh_students)
        button_layout.addWidget(self.refresh_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        self.tab_widget.addTab(tab, "👨‍🎓 Students")
        
        # Load initial data
        self.refresh_students()
    
    def refresh_students(self):
        """Refresh student table"""
        self.student_table.setRowCount(0)
        students = self.db.get_students()
        
        for row, student in enumerate(students):
            self.student_table.insertRow(row)
            self.student_table.setItem(row, 0, QTableWidgetItem(student['id']))
            self.student_table.setItem(row, 1, QTableWidgetItem(student['name']))
            self.student_table.setItem(row, 2, QTableWidgetItem(student['email']))
            self.student_table.setItem(row, 3, QTableWidgetItem(student['phone']))
            self.student_table.setItem(row, 4, QTableWidgetItem(student['branch']))
            self.student_table.setItem(row, 5, QTableWidgetItem(student['year']))
            self.student_table.setItem(row, 6, QTableWidgetItem(student['cgpa']))
            
            status = '✅ Placed' if student.get('placed', False) else '❌ Not Placed'
            status_item = QTableWidgetItem(status)
            if student.get('placed', False):
                status_item.setForeground(QColor(39, 174, 96))
            else:
                status_item.setForeground(QColor(231, 76, 60))
            self.student_table.setItem(row, 7, status_item)
    
    def search_students(self):
        """Search students based on input"""
        search_text = self.search_input.text().lower()
        if not search_text:
            self.refresh_students()
            return
        
        for row in range(self.student_table.rowCount()):
            match = False
            for col in range(self.student_table.columnCount()):
                item = self.student_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.student_table.setRowHidden(row, not match)
    
    def filter_students(self):
        """Filter students by placement status"""
        filter_text = self.filter_combo.currentText()
        if filter_text == 'All Students':
            for row in range(self.student_table.rowCount()):
                self.student_table.setRowHidden(row, False)
            return
        
        for row in range(self.student_table.rowCount()):
            status_item = self.student_table.item(row, 7)
            if status_item:
                is_placed = 'Placed' in status_item.text()
                if filter_text == 'Placed':
                    self.student_table.setRowHidden(row, not is_placed)
                else:  # Not Placed
                    self.student_table.setRowHidden(row, is_placed)
    
    def on_student_selected(self):
        """Handle student selection"""
        selected = self.student_table.selectedItems()
        if selected:
            self.edit_btn.setEnabled(True)
            self.delete_btn.setEnabled(True)
        else:
            self.edit_btn.setEnabled(False)
            self.delete_btn.setEnabled(False)
    
    def show_add_student_dialog(self):
        """Show add student dialog"""
        dialog = StudentDialog(self, self.db, self.validator)
        if dialog.exec_():
            self.refresh_students()
            self.update_dashboard()
            self.statusBar.showMessage("✅ Student added successfully!")
    
    def show_edit_student_dialog(self):
        """Show edit student dialog"""
        selected = self.student_table.selectedItems()
        if selected:
            row = selected[0].row()
            student_id = self.student_table.item(row, 0).text()
            student = self.db.get_student(student_id)
            if student:
                dialog = StudentDialog(self, self.db, self.validator, student)
                if dialog.exec_():
                    self.refresh_students()
                    self.update_dashboard()
                    self.statusBar.showMessage("✅ Student updated successfully!")
    
    def delete_student(self):
        """Delete selected student"""
        selected = self.student_table.selectedItems()
        if not selected:
            return
        
        row = selected[0].row()
        student_id = self.student_table.item(row, 0).text()
        student = self.db.get_student(student_id)
        
        if student:
            reply = QMessageBox.question(
                self, 'Confirm Delete',
                f'Are you sure you want to delete "{student["name"]}"?',
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                if self.db.delete_student(student_id):
                    self.refresh_students()
                    self.update_dashboard()
                    self.statusBar.showMessage("✅ Student deleted successfully!")
                else:
                    QMessageBox.warning(self, 'Error', 'Failed to delete student')
    
    # ============================================================
    # COMPANIES TAB
    # ============================================================
    
    def create_companies_tab(self):
        """Create companies management tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Company table
        self.company_table = QTableWidget()
        self.company_table.setColumnCount(7)
        self.company_table.setHorizontalHeaderLabels(['ID', 'Name', 'Industry', 'Location', 'Package (LPA)', 'Roles', 'Criteria'])
        self.company_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.company_table.setSelectionMode(QTableWidget.SingleSelection)
        self.company_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.company_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        add_company_btn = QPushButton("➕ Add Company")
        add_company_btn.clicked.connect(self.show_add_company_dialog)
        button_layout.addWidget(add_company_btn)
        
        self.refresh_companies_btn = QPushButton("🔄 Refresh")
        self.refresh_companies_btn.clicked.connect(self.refresh_companies)
        button_layout.addWidget(self.refresh_companies_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        self.tab_widget.addTab(tab, "🏢 Companies")
        
        # Load initial data
        self.refresh_companies()
    
    def refresh_companies(self):
        """Refresh company table"""
        self.company_table.setRowCount(0)
        companies = self.db.get_companies()
        
        for row, company in enumerate(companies):
            self.company_table.insertRow(row)
            self.company_table.setItem(row, 0, QTableWidgetItem(company['id']))
            self.company_table.setItem(row, 1, QTableWidgetItem(company['name']))
            self.company_table.setItem(row, 2, QTableWidgetItem(company['industry']))
            self.company_table.setItem(row, 3, QTableWidgetItem(company['location']))
            self.company_table.setItem(row, 4, QTableWidgetItem(company['package']))
            self.company_table.setItem(row, 5, QTableWidgetItem(company['roles']))
            self.company_table.setItem(row, 6, QTableWidgetItem(company['criteria']))
    
    def show_add_company_dialog(self):
        """Show add company dialog"""
        dialog = CompanyDialog(self, self.db, self.validator)
        if dialog.exec_():
            self.refresh_companies()
            self.update_dashboard()
            self.statusBar.showMessage("✅ Company added successfully!")
    
    # ============================================================
    # APPLICATIONS TAB
    # ============================================================
    
    def create_applications_tab(self):
        """Create applications tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Application table
        self.application_table = QTableWidget()
        self.application_table.setColumnCount(5)
        self.application_table.setHorizontalHeaderLabels(['ID', 'Student ID', 'Company ID', 'Status', 'Date'])
        self.application_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.application_table.setSelectionMode(QTableWidget.SingleSelection)
        self.application_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.application_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        add_app_btn = QPushButton("➕ Add Application")
        add_app_btn.clicked.connect(self.show_add_application_dialog)
        button_layout.addWidget(add_app_btn)
        
        self.refresh_apps_btn = QPushButton("🔄 Refresh")
        self.refresh_apps_btn.clicked.connect(self.refresh_applications)
        button_layout.addWidget(self.refresh_apps_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        self.tab_widget.addTab(tab, "📋 Applications")
        
        # Load initial data
        self.refresh_applications()
    
    def refresh_applications(self):
        """Refresh application table"""
        self.application_table.setRowCount(0)
        applications = self.db.get_applications()
        
        for row, app in enumerate(applications):
            self.application_table.insertRow(row)
            self.application_table.setItem(row, 0, QTableWidgetItem(app['id']))
            self.application_table.setItem(row, 1, QTableWidgetItem(app['student_id']))
            self.application_table.setItem(row, 2, QTableWidgetItem(app['company_id']))
            
            status_item = QTableWidgetItem(app['status'])
            if app['status'] == 'Selected':
                status_item.setForeground(QColor(39, 174, 96))
            elif app['status'] == 'Rejected':
                status_item.setForeground(QColor(231, 76, 60))
            elif app['status'] == 'Shortlisted':
                status_item.setForeground(QColor(241, 196, 15))
            self.application_table.setItem(row, 3, status_item)
            
            self.application_table.setItem(row, 4, QTableWidgetItem(app['date']))
    
    def show_add_application_dialog(self):
        """Show add application dialog"""
        dialog = ApplicationDialog(self, self.db, self.validator)
        if dialog.exec_():
            self.refresh_applications()
            self.update_dashboard()
            self.statusBar.showMessage("✅ Application added successfully!")
    
    # ============================================================
    # PLACEMENTS TAB
    # ============================================================
    
    def create_placements_tab(self):
        """Create placements tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Placement table
        self.placement_table = QTableWidget()
        self.placement_table.setColumnCount(5)
        self.placement_table.setHorizontalHeaderLabels(['ID', 'Student ID', 'Company ID', 'Package (LPA)', 'Date'])
        self.placement_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.placement_table.setSelectionMode(QTableWidget.SingleSelection)
        self.placement_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.placement_table)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        add_placement_btn = QPushButton("➕ Add Placement")
        add_placement_btn.clicked.connect(self.show_add_placement_dialog)
        button_layout.addWidget(add_placement_btn)
        
        self.refresh_placements_btn = QPushButton("🔄 Refresh")
        self.refresh_placements_btn.clicked.connect(self.refresh_placements)
        button_layout.addWidget(self.refresh_placements_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        self.tab_widget.addTab(tab, "🏆 Placements")
        
        # Load initial data
        self.refresh_placements()
    
    def refresh_placements(self):
        """Refresh placement table"""
        self.placement_table.setRowCount(0)
        placements = self.db.get_placements()
        
        for row, placement in enumerate(placements):
            self.placement_table.insertRow(row)
            self.placement_table.setItem(row, 0, QTableWidgetItem(placement['id']))
            self.placement_table.setItem(row, 1, QTableWidgetItem(placement['student_id']))
            self.placement_table.setItem(row, 2, QTableWidgetItem(placement['company_id']))
            self.placement_table.setItem(row, 3, QTableWidgetItem(placement['package']))
            self.placement_table.setItem(row, 4, QTableWidgetItem(placement['date']))
    
    def show_add_placement_dialog(self):
        """Show add placement dialog"""
        dialog = PlacementDialog(self, self.db, self.validator)
        if dialog.exec_():
            self.refresh_placements()
            self.update_dashboard()
            self.statusBar.showMessage("✅ Placement added successfully!")
    
    # ============================================================
    # REPORTS TAB
    # ============================================================
    
    def create_reports_tab(self):
        """Create reports tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Report buttons
        button_layout = QHBoxLayout()
        
        placement_report_btn = QPushButton("📊 Placement Report")
        placement_report_btn.clicked.connect(self.generate_placement_report)
        button_layout.addWidget(placement_report_btn)
        
        company_report_btn = QPushButton("🏢 Company Report")
        company_report_btn.clicked.connect(self.generate_company_report)
        button_layout.addWidget(company_report_btn)
        
        export_csv_btn = QPushButton("💾 Export to CSV")
        export_csv_btn.clicked.connect(self.export_to_csv)
        button_layout.addWidget(export_csv_btn)
        
        export_json_btn = QPushButton("📄 Export to JSON")
        export_json_btn.clicked.connect(self.export_to_json)
        button_layout.addWidget(export_json_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        # Report display
        self.report_text = QTextEdit()
        self.report_text.setReadOnly(True)
        self.report_text.setStyleSheet("font-size: 12px;")
        layout.addWidget(self.report_text)
        
        self.tab_widget.addTab(tab, "📊 Reports")
    
    def generate_placement_report(self):
        """Generate placement report"""
        stats = self.db.get_statistics()
        
        report = "📊 PLACEMENT REPORT\n"
        report += "=" * 50 + "\n\n"
        report += f"Total Students: {stats['total_students']}\n"
        report += f"Students Placed: {stats['placed_students']}\n"
        report += f"Placement Rate: {stats['placement_rate']:.1f}%\n"
        report += f"Average Package: ₹{stats['avg_package']:.1f} LPA\n"
        report += f"Total Companies: {stats['total_companies']}\n"
        report += f"Total Applications: {stats['total_applications']}\n"
        
        self.report_text.setText(report)
    
    def generate_company_report(self):
        """Generate company-wise report"""
        company_stats = self.db.get_company_stats()
        
        report = "🏢 COMPANY-WISE REPORT\n"
        report += "=" * 50 + "\n\n"
        
        for company, stats in company_stats.items():
            report += f"\n{company}:\n"
            report += f"  Total Applications: {stats['total_applications']}\n"
            report += f"  Selected: {stats['selected']}\n"
            report += f"  Selection Rate: {stats['selection_rate']:.1f}%\n"
        
        self.report_text.setText(report)
    
    def export_to_csv(self):
        """Export data to CSV"""
        try:
            filename, _ = QFileDialog.getSaveFileName(
                self, 'Save CSV', '', 'CSV Files (*.csv)'
            )
            
            if filename:
                data = {
                    'students': self.db.get_students(),
                    'companies': self.db.get_companies(),
                    'applications': self.db.get_applications(),
                    'placements': self.db.get_placements()
                }
                
                with open(filename, 'w') as f:
                    for key, items in data.items():
                        f.write(f"\n{key.upper()}\n")
                        if items:
                            headers = items[0].keys()
                            f.write(','.join(headers) + '\n')
                            for item in items:
                                f.write(','.join(str(item.get(h, '')) for h in headers) + '\n')
                
                QMessageBox.information(self, 'Success', f'Data exported to {filename}')
                self.statusBar.showMessage("✅ Data exported to CSV")
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Export failed: {str(e)}')
    
    def export_to_json(self):
        """Export data to JSON"""
        try:
            filename, _ = QFileDialog.getSaveFileName(
                self, 'Save JSON', '', 'JSON Files (*.json)'
            )
            
            if filename:
                data = {
                    'students': self.db.get_students(),
                    'companies': self.db.get_companies(),
                    'applications': self.db.get_applications(),
                    'placements': self.db.get_placements()
                }
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2)
                QMessageBox.information(self, 'Success', f'Data exported to {filename}')
                self.statusBar.showMessage("✅ Data exported to JSON")
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Export failed: {str(e)}')
    
    def update_dashboard(self):
        """Update dashboard statistics"""
        stats = self.db.get_statistics()
        
        if 'total_students' in self.stat_cards:
            self.update_stat_card('total_students', str(stats['total_students']))
            self.update_stat_card('placed_students', str(stats['placed_students']))
            self.update_stat_card('placement_rate', f"{stats['placement_rate']:.1f}%")
            self.update_stat_card('total_companies', str(stats['total_companies']))
            self.update_stat_card('total_applications', str(stats['total_applications']))
            self.update_stat_card('avg_package', f"₹{stats['avg_package']:.1f} LPA")
    
    def update_stat_card(self, key, value):
        """Update a stat card value"""
        if key in self.stat_cards:
            card = self.stat_cards[key]
            layout = card.layout()
            if layout and layout.count() > 0:
                value_label = layout.itemAt(0).widget()
                if isinstance(value_label, QLabel):
                    value_label.setText(value)
    
    # ============================================================
    # EVENT HANDLING
    # ============================================================
    
    def on_tab_changed(self, index):
        """Handle tab change event"""
        tab_name = self.tab_widget.tabText(index)
        self.statusBar.showMessage(f"📑 Switched to {tab_name}")
        
        # Update data when switching tabs
        if index == 1:  # Students tab
            self.refresh_students()
        elif index == 2:  # Companies tab
            self.refresh_companies()
        elif index == 3:  # Applications tab
            self.refresh_applications()
        elif index == 4:  # Placements tab
            self.refresh_placements()
    
    def eventFilter(self, obj, event):
        """Handle keyboard events"""
        if event.type() == QEvent.KeyPress:
            # Ctrl+F for search
            if event.key() == Qt.Key_F and event.modifiers() == Qt.ControlModifier:
                if self.tab_widget.currentIndex() == 1:  # Students tab
                    self.search_input.setFocus()
                    self.search_input.selectAll()
                    return True
            
            # Escape to clear search
            if event.key() == Qt.Key_Escape:
                if self.tab_widget.currentIndex() == 1:  # Students tab
                    self.search_input.clear()
                    self.refresh_students()
                    return True
        
        return super().eventFilter(obj, event)
    
    def show_login_dialog(self):
        """Show login dialog"""
        dialog = LoginDialog(self)
        if dialog.exec_():
            self.current_user = dialog.username
            self.user_label.setText(f"👤 {self.current_user}")
            self.statusBar.showMessage(f"✅ Logged in as {self.current_user}")
    
    def closeEvent(self, event):
        """Handle window close event"""
        reply = QMessageBox.question(
            self, 'Confirm Exit',
            'Are you sure you want to exit the application?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


# ============================================================
# STUDENT DIALOG
# ============================================================

class StudentDialog(QDialog):
    """Dialog for adding/editing students"""
    
    def __init__(self, parent, db, validator, student=None):
        super().__init__(parent)
        self.db = db
        self.validator = validator
        self.student = student
        self.init_ui()
    
    def init_ui(self):
        """Initialize the dialog UI"""
        self.setWindowTitle('👨‍🎓 Student Details')
        self.setModal(True)
        self.setMinimumWidth(500)
        
        layout = QFormLayout()
        
        # ID
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText('e.g., S001')
        layout.addRow('Student ID:', self.id_input)
        
        # Name
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText('Full name')
        layout.addRow('Name:', self.name_input)
        
        # Email
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText('email@college.edu')
        layout.addRow('Email:', self.email_input)
        
        # Phone
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText('+1234567890')
        layout.addRow('Phone:', self.phone_input)
        
        # Branch
        self.branch_input = QLineEdit()
        self.branch_input.setPlaceholderText('Computer Science')
        layout.addRow('Branch:', self.branch_input)
        
        # Year
        self.year_input = QLineEdit()
        self.year_input.setPlaceholderText('2024')
        layout.addRow('Year:', self.year_input)
        
        # CGPA
        self.cgpa_input = QLineEdit()
        self.cgpa_input.setPlaceholderText('9.2')
        layout.addRow('CGPA:', self.cgpa_input)
        
        # Skills
        self.skills_input = QLineEdit()
        self.skills_input.setPlaceholderText('Python, Java, SQL')
        layout.addRow('Skills:', self.skills_input)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addRow(button_box)
        
        self.setLayout(layout)
        
        # If editing, populate fields
        if self.student:
            self.id_input.setText(self.student['id'])
            self.id_input.setReadOnly(True)
            self.name_input.setText(self.student['name'])
            self.email_input.setText(self.student['email'])
            self.phone_input.setText(self.student['phone'])
            self.branch_input.setText(self.student['branch'])
            self.year_input.setText(self.student['year'])
            self.cgpa_input.setText(self.student['cgpa'])
            self.skills_input.setText(self.student['skills'])
    
    def accept(self):
        """Validate and accept the dialog"""
        # Validate inputs
        fields = {
            'id': self.id_input.text().strip(),
            'name': self.name_input.text().strip(),
            'email': self.email_input.text().strip(),
            'phone': self.phone_input.text().strip(),
            'branch': self.branch_input.text().strip(),
            'year': self.year_input.text().strip(),
            'cgpa': self.cgpa_input.text().strip(),
            'skills': self.skills_input.text().strip()
        }
        
        # Validate each field
        for field, value in fields.items():
            if not value:
                QMessageBox.warning(self, 'Validation Error', 
                                   f'{field.capitalize()} is required')
                return
            
            if not self.validator.validate(field, value):
                QMessageBox.warning(self, 'Validation Error', 
                                   self.validator.get_error_message(field))
                return
        
        # Create student data
        student_data = {
            'id': fields['id'],
            'name': fields['name'],
            'email': fields['email'],
            'phone': fields['phone'],
            'branch': fields['branch'],
            'year': fields['year'],
            'cgpa': fields['cgpa'],
            'skills': fields['skills'],
            'placed': self.student.get('placed', False) if self.student else False
        }
        
        # Save
        if self.student:
            self.db.update_student(self.student['id'], student_data)
        else:
            self.db.add_student(student_data)
        
        super().accept()


# ============================================================
# COMPANY DIALOG
# ============================================================

class CompanyDialog(QDialog):
    """Dialog for adding companies"""
    
    def __init__(self, parent, db, validator):
        super().__init__(parent)
        self.db = db
        self.validator = validator
        self.init_ui()
    
    def init_ui(self):
        """Initialize the dialog UI"""
        self.setWindowTitle('🏢 Company Details')
        self.setModal(True)
        self.setMinimumWidth(500)
        
        layout = QFormLayout()
        
        # ID
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText('e.g., C001')
        layout.addRow('Company ID:', self.id_input)
        
        # Name
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText('Company name')
        layout.addRow('Name:', self.name_input)
        
        # Industry
        self.industry_input = QLineEdit()
        self.industry_input.setPlaceholderText('Technology')
        layout.addRow('Industry:', self.industry_input)
        
        # Location
        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText('Bangalore')
        layout.addRow('Location:', self.location_input)
        
        # Package
        self.package_input = QLineEdit()
        self.package_input.setPlaceholderText('20.0')
        layout.addRow('Package (LPA):', self.package_input)
        
        # Roles
        self.roles_input = QLineEdit()
        self.roles_input.setPlaceholderText('Software Engineer')
        layout.addRow('Roles:', self.roles_input)
        
        # Criteria
        self.criteria_input = QLineEdit()
        self.criteria_input.setPlaceholderText('CGPA > 8.0')
        layout.addRow('Criteria:', self.criteria_input)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addRow(button_box)
        
        self.setLayout(layout)
    
    def accept(self):
        """Validate and accept the dialog"""
        fields = {
            'id': self.id_input.text().strip(),
            'name': self.name_input.text().strip(),
            'industry': self.industry_input.text().strip(),
            'location': self.location_input.text().strip(),
            'package': self.package_input.text().strip(),
            'roles': self.roles_input.text().strip(),
            'criteria': self.criteria_input.text().strip()
        }
        
        # Validate each field
        for field, value in fields.items():
            if not value:
                QMessageBox.warning(self, 'Validation Error',
                                   f'{field.capitalize()} is required')
                return
        
        # Create company data
        company_data = {
            'id': fields['id'],
            'name': fields['name'],
            'industry': fields['industry'],
            'location': fields['location'],
            'package': fields['package'],
            'roles': fields['roles'],
            'criteria': fields['criteria']
        }
        
        self.db.add_company(company_data)
        super().accept()


# ============================================================
# APPLICATION DIALOG
# ============================================================

class ApplicationDialog(QDialog):
    """Dialog for adding applications"""
    
    def __init__(self, parent, db, validator):
        super().__init__(parent)
        self.db = db
        self.validator = validator
        self.init_ui()
    
    def init_ui(self):
        """Initialize the dialog UI"""
        self.setWindowTitle('📋 Application Details')
        self.setModal(True)
        self.setMinimumWidth(500)
        
        layout = QFormLayout()
        
        # ID
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText('e.g., A001')
        layout.addRow('Application ID:', self.id_input)
        
        # Student ID
        self.student_input = QComboBox()
        self.student_input.setEditable(True)
        for student in self.db.get_students():
            self.student_input.addItem(f"{student['id']} - {student['name']}")
        layout.addRow('Student:', self.student_input)
        
        # Company ID
        self.company_input = QComboBox()
        self.company_input.setEditable(True)
        for company in self.db.get_companies():
            self.company_input.addItem(f"{company['id']} - {company['name']}")
        layout.addRow('Company:', self.company_input)
        
        # Status
        self.status_input = QComboBox()
        self.status_input.addItems(['Pending', 'Shortlisted', 'Selected', 'Rejected'])
        layout.addRow('Status:', self.status_input)
        
        # Date
        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setCalendarPopup(True)
        layout.addRow('Date:', self.date_input)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addRow(button_box)
        
        self.setLayout(layout)
    
    def accept(self):
        """Validate and accept the dialog"""
        student_text = self.student_input.currentText()
        company_text = self.company_input.currentText()
        
        if not student_text or not company_text:
            QMessageBox.warning(self, 'Error', 'Please select student and company')
            return
        
        student_id = student_text.split(' - ')[0]
        company_id = company_text.split(' - ')[0]
        
        # Create application data
        app_data = {
            'id': self.id_input.text().strip(),
            'student_id': student_id,
            'company_id': company_id,
            'status': self.status_input.currentText(),
            'date': self.date_input.date().toString('yyyy-MM-dd')
        }
        
        self.db.add_application(app_data)
        super().accept()


# ============================================================
# PLACEMENT DIALOG
# ============================================================

class PlacementDialog(QDialog):
    """Dialog for adding placements"""
    
    def __init__(self, parent, db, validator):
        super().__init__(parent)
        self.db = db
        self.validator = validator
        self.init_ui()
    
    def init_ui(self):
        """Initialize the dialog UI"""
        self.setWindowTitle('🏆 Placement Details')
        self.setModal(True)
        self.setMinimumWidth(500)
        
        layout = QFormLayout()
        
        # ID
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText('e.g., P001')
        layout.addRow('Placement ID:', self.id_input)
        
        # Student ID
        self.student_input = QComboBox()
        self.student_input.setEditable(True)
        for student in self.db.get_students():
            if not student.get('placed', False):
                self.student_input.addItem(f"{student['id']} - {student['name']}")
        layout.addRow('Student:', self.student_input)
        
        # Company ID
        self.company_input = QComboBox()
        self.company_input.setEditable(True)
        for company in self.db.get_companies():
            self.company_input.addItem(f"{company['id']} - {company['name']}")
        layout.addRow('Company:', self.company_input)
        
        # Package
        self.package_input = QLineEdit()
        self.package_input.setPlaceholderText('20.0')
        layout.addRow('Package (LPA):', self.package_input)
        
        # Date
        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setCalendarPopup(True)
        layout.addRow('Date:', self.date_input)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addRow(button_box)
        
        self.setLayout(layout)
    
    def accept(self):
        """Validate and accept the dialog"""
        student_text = self.student_input.currentText()
        company_text = self.company_input.currentText()
        
        if not student_text or not company_text:
            QMessageBox.warning(self, 'Error', 'Please select student and company')
            return
        
        student_id = student_text.split(' - ')[0]
        company_id = company_text.split(' - ')[0]
        
        # Validate package
        package = self.package_input.text().strip()
        if not package:
            QMessageBox.warning(self, 'Error', 'Package is required')
            return
        
        try:
            float(package)
        except ValueError:
            QMessageBox.warning(self, 'Error', 'Package must be a valid number')
            return
        
        # Create placement data
        placement_data = {
            'id': self.id_input.text().strip(),
            'student_id': student_id,
            'company_id': company_id,
            'package': package,
            'date': self.date_input.date().toString('yyyy-MM-dd')
        }
        
        self.db.add_placement(placement_data)
        
        # Update student status
        student = self.db.get_student(student_id)
        if student:
            student['placed'] = True
        
        super().accept()


# ============================================================
# LOGIN DIALOG
# ============================================================

class LoginDialog(QDialog):
    """Login dialog"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.username = None
        self.init_ui()
    
    def init_ui(self):
        """Initialize the login dialog"""
        self.setWindowTitle('🔑 Login')
        self.setModal(True)
        self.setFixedSize(350, 200)
        
        layout = QVBoxLayout()
        
        # Icon and title
        title_label = QLabel("🎓 Career Christ")
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        subtitle_label = QLabel("College Placement Portal")
        subtitle_label.setStyleSheet("font-size: 12px; color: #7f8c8d;")
        subtitle_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle_label)
        
        layout.addSpacing(10)
        
        form_layout = QFormLayout()
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Enter username')
        form_layout.addRow('Username:', self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText('Enter password')
        form_layout.addRow('Password:', self.password_input)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        login_btn = QPushButton('🔑 Login')
        login_btn.setObjectName("success")
        login_btn.clicked.connect(self.login)
        button_layout.addWidget(login_btn)
        
        cancel_btn = QPushButton('Cancel')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        
        # Set focus
        self.username_input.setFocus()
        
        # Enter key events
        self.username_input.returnPressed.connect(self.login)
        self.password_input.returnPressed.connect(self.login)
    
    def login(self):
        """Handle login"""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, 'Error', 'Please enter both username and password')
            return
        
        # Simple validation
        if len(username) < 3:
            QMessageBox.warning(self, 'Error', 'Username must be at least 3 characters')
            return
        
        if len(password) < 6:
            QMessageBox.warning(self, 'Error', 'Password must be at least 6 characters')
            return
        
        self.username = username
        QMessageBox.information(self, 'Success', f'Welcome to Career Christ, {username}!')
        self.accept()


# ============================================================
# PART 4: STREAMLIT WEB APPLICATION
# ============================================================

def create_streamlit_app():
    """Create Streamlit web application code"""
    return '''
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Career Christ - Placement Portal",
    page_icon="🎓",
    layout="wide"
)

# Title
st.title("🎓 Career Christ")
st.subheader("College Placement Portal")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Students", "Companies", "Applications", "Placements", "Reports"]
)

# Initialize session state
if 'students' not in st.session_state:
    st.session_state.students = [
        {'id': 'S001', 'name': 'John Doe', 'email': 'john@college.edu', 'phone': '+1234567890',
         'branch': 'Computer Science', 'year': '2024', 'cgpa': '9.2', 'skills': 'Python, Java, SQL',
         'placed': False},
        {'id': 'S002', 'name': 'Jane Smith', 'email': 'jane@college.edu', 'phone': '+9876543210',
         'branch': 'Electronics', 'year': '2024', 'cgpa': '8.7', 'skills': 'C++, Embedded, Python',
         'placed': True},
    ]

if 'companies' not in st.session_state:
    st.session_state.companies = [
        {'id': 'C001', 'name': 'Google', 'industry': 'Technology', 'location': 'Bangalore',
         'package': '25.0', 'roles': 'Software Engineer', 'criteria': 'CGPA > 8.0, CS/IT'},
        {'id': 'C002', 'name': 'Microsoft', 'industry': 'Technology', 'location': 'Hyderabad',
         'package': '22.0', 'roles': 'SDE, Data Scientist', 'criteria': 'CGPA > 8.5'},
    ]

if 'applications' not in st.session_state:
    st.session_state.applications = []

if 'placements' not in st.session_state:
    st.session_state.placements = []

# DASHBOARD
if page == "Dashboard":
    col1, col2, col3, col4 = st.columns(4)
    
    total_students = len(st.session_state.students)
    placed = sum(1 for s in st.session_state.students if s['placed'])
    
    with col1:
        st.metric("👨‍🎓 Total Students", total_students)
    with col2:
        st.metric("✅ Placed", placed)
    with col3:
        rate = (placed/total_students*100) if total_students > 0 else 0
        st.metric("📈 Placement Rate", f"{rate:.1f}%")
    with col4:
        st.metric("🏢 Companies", len(st.session_state.companies))
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Placement Status")
        fig, ax = plt.subplots()
        ax.pie([placed, total_students-placed], labels=['Placed', 'Not Placed'], 
               autopct='%1.1f%%', colors=['#27ae60', '#e74c3c'])
        st.pyplot(fig)
    
    with col2:
        st.subheader("Branch Distribution")
        branches = {}
        for s in st.session_state.students:
            branch = s['branch']
            branches[branch] = branches.get(branch, 0) + 1
        if branches:
            fig, ax = plt.subplots()
            ax.bar(branches.keys(), branches.values(), color='#3498db')
            ax.set_xlabel('Branch')
            ax.set_ylabel('Count')
            st.pyplot(fig)

# STUDENTS
elif page == "Students":
    st.header("👨‍🎓 Student Management")
    
    # Add student form
    with st.expander("➕ Add New Student"):
        col1, col2 = st.columns(2)
        with col1:
            new_id = st.text_input("Student ID", "S006")
            new_name = st.text_input("Name")
            new_email = st.text_input("Email")
            new_phone = st.text_input("Phone")
        with col2:
            new_branch = st.selectbox("Branch", ["Computer Science", "Electronics", "Mechanical", "IT"])
            new_year = st.selectbox("Year", ["2023", "2024", "2025", "2026"])
            new_cgpa = st.text_input("CGPA", "9.0")
            new_skills = st.text_input("Skills")
        
        if st.button("Add Student"):
            student = {
                'id': new_id,
                'name': new_name,
                'email': new_email,
                'phone': new_phone,
                'branch': new_branch,
                'year': new_year,
                'cgpa': new_cgpa,
                'skills': new_skills,
                'placed': False
            }
            st.session_state.students.append(student)
            st.success("Student added successfully!")
            st.rerun()
    
    # Display students
    df = pd.DataFrame(st.session_state.students)
    st.dataframe(df, use_container_width=True)

# COMPANIES
elif page == "Companies":
    st.header("🏢 Company Management")
    
    # Add company form
    with st.expander("➕ Add New Company"):
        col1, col2 = st.columns(2)
        with col1:
            new_id = st.text_input("Company ID", "C003")
            new_name = st.text_input("Company Name")
            new_industry = st.text_input("Industry")
            new_location = st.text_input("Location")
        with col2:
            new_package = st.text_input("Package (LPA)")
            new_roles = st.text_input("Roles")
            new_criteria = st.text_input("Criteria")
        
        if st.button("Add Company"):
            company = {
                'id': new_id,
                'name': new_name,
                'industry': new_industry,
                'location': new_location,
                'package': new_package,
                'roles': new_roles,
                'criteria': new_criteria
            }
            st.session_state.companies.append(company)
            st.success("Company added successfully!")
            st.rerun()
    
    # Display companies
    df = pd.DataFrame(st.session_state.companies)
    st.dataframe(df, use_container_width=True)

# APPLICATIONS
elif page == "Applications":
    st.header("📋 Application Management")
    
    # Add application form
    with st.expander("➕ Add New Application"):
        col1, col2 = st.columns(2)
        with col1:
            new_id = st.text_input("Application ID", "A006")
            student_ids = [s['id'] for s in st.session_state.students]
            selected_student = st.selectbox("Student", student_ids)
        with col2:
            company_ids = [c['id'] for c in st.session_state.companies]
            selected_company = st.selectbox("Company", company_ids)
            status = st.selectbox("Status", ["Pending", "Shortlisted", "Selected", "Rejected"])
        
        if st.button("Add Application"):
            application = {
                'id': new_id,
                'student_id': selected_student,
                'company_id': selected_company,
                'status': status,
                'date': datetime.now().strftime('%Y-%m-%d')
            }
            st.session_state.applications.append(application)
            st.success("Application added successfully!")
            st.rerun()
    
    # Display applications
    if st.session_state.applications:
        df = pd.DataFrame(st.session_state.applications)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No applications yet")

# PLACEMENTS
elif page == "Placements":
    st.header("🏆 Placement Management")
    
    # Add placement form
    with st.expander("➕ Add New Placement"):
        col1, col2 = st.columns(2)
        with col1:
            new_id = st.text_input("Placement ID", "P003")
            unplaced_students = [s['id'] for s in st.session_state.students if not s['placed']]
            if unplaced_students:
                selected_student = st.selectbox("Student", unplaced_students)
            else:
                st.warning("No unplaced students available")
                selected_student = None
        with col2:
            company_ids = [c['id'] for c in st.session_state.companies]
            selected_company = st.selectbox("Company", company_ids)
            package = st.text_input("Package (LPA)")
        
        if st.button("Add Placement") and selected_student:
            placement = {
                'id': new_id,
                'student_id': selected_student,
                'company_id': selected_company,
                'package': package,
                'date': datetime.now().strftime('%Y-%m-%d')
            }
            st.session_state.placements.append(placement)
            
            # Update student status
            for s in st.session_state.students:
                if s['id'] == selected_student:
                    s['placed'] = True
            st.success("Placement added successfully!")
            st.rerun()
    
    # Display placements
    if st.session_state.placements:
        df = pd.DataFrame(st.session_state.placements)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No placements yet")

# REPORTS
elif page == "Reports":
    st.header("📊 Reports")
    
    report_type = st.selectbox("Select Report", ["Placement Report", "Company Report"])
    
    if report_type == "Placement Report":
        total = len(st.session_state.students)
        placed = sum(1 for s in st.session_state.students if s['placed'])
        
        st.subheader("📈 Placement Statistics")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Students", total)
        with col2:
            st.metric("Placed", placed)
        with col3:
            rate = (placed/total*100) if total > 0 else 0
            st.metric("Rate", f"{rate:.1f}%")
        
        # Branch-wise placement
        st.subheader("Branch-wise Placement")
        branch_data = {}
        for s in st.session_state.students:
            branch = s['branch']
            if branch not in branch_data:
                branch_data[branch] = {'total': 0, 'placed': 0}
            branch_data[branch]['total'] += 1
            if s['placed']:
                branch_data[branch]['placed'] += 1
        
        if branch_data:
            df = pd.DataFrame([
                {'Branch': b, 'Total': d['total'], 'Placed': d['placed'], 
                 'Rate': f"{(d['placed']/d['total']*100):.1f}%"}
                for b, d in branch_data.items()
            ])
            st.dataframe(df, use_container_width=True)
    
    elif report_type == "Company Report":
        st.subheader("🏢 Company-wise Statistics")
        
        company_stats = {}
        for app in st.session_state.applications:
            company_id = app['company_id']
            if company_id not in company_stats:
                company_stats[company_id] = {'total': 0, 'selected': 0}
            company_stats[company_id]['total'] += 1
            if app['status'] == 'Selected':
                company_stats[company_id]['selected'] += 1
        
        if company_stats:
            data = []
            for c_id, stats in company_stats.items():
                company = next((c for c in st.session_state.companies if c['id'] == c_id), None)
                if company:
                    rate = (stats['selected']/stats['total']*100) if stats['total'] > 0 else 0
                    data.append({
                        'Company': company['name'],
                        'Applications': stats['total'],
                        'Selected': stats['selected'],
                        'Selection Rate': f"{rate:.1f}%"
                    })
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No applications data available")

# Footer
st.sidebar.markdown("---")
st.sidebar.info("🎓 Career Christ - College Placement Portal")
st.sidebar.caption("© 2026 Career Christ | All Rights Reserved")
'''

# ============================================================
# PART 5: MAIN APPLICATION
# ============================================================

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Set application icon
    app.setWindowIcon(QIcon())
    
    window = CareerChristPortal()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()