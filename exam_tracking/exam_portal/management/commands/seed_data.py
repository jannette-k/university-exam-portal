# exam_portal/management/commands/seed_data.py
"""
Management command to seed the database with realistic Kenyan university data
Usage: python manage.py seed_data
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction
from django.utils import timezone
from exam_portal.models import (
    UserProfile, Student, ExamOfficer, Lecturer, Unit, 
    UnitAssignment, ExamApplication, Notification
)
import random
from datetime import datetime, timedelta


class Command(BaseCommand):
    help = 'Seeds the database with realistic Kenyan university data (Murang\'a University focus)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before seeding',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write(self.style.WARNING('Clearing existing data...'))
            self.clear_data()
        
        self.stdout.write(self.style.SUCCESS('Starting data seeding...'))
        
        with transaction.atomic():
            # Create users in order
            self.create_exam_officers()
            self.create_lecturers()
            self.create_students()
            self.create_units()
            self.create_unit_assignments()
            self.create_exam_applications()
        
        self.stdout.write(self.style.SUCCESS('✓ Database seeded successfully!'))
        self.print_summary()

    def clear_data(self):
        """Clear all existing data"""
        ExamApplication.objects.all().delete()
        UnitAssignment.objects.all().delete()
        Unit.objects.all().delete()
        Notification.objects.all().delete()
        Student.objects.all().delete()
        Lecturer.objects.all().delete()
        ExamOfficer.objects.all().delete()
        UserProfile.objects.all().delete()
        User.objects.exclude(is_superuser=True).delete()
        self.stdout.write(self.style.SUCCESS('✓ Data cleared'))

    def create_exam_officers(self):
        """Create exam officers for different schools"""
        officers_data = [
            {
                'username': 'officer_general',
                'first_name': 'Peter',
                'last_name': 'Kamau',
                'email': 'peter.kamau@mu.ac.ke',
                'officer_id': 'OFF001',
                'department': 'GENERAL',
                'phone': '+254712345001'
            },
            {
                'username': 'officer_socs',
                'first_name': 'Mary',
                'last_name': 'Wanjiru',
                'email': 'mary.wanjiru@mu.ac.ke',
                'officer_id': 'OFF002',
                'department': 'SOCS',
                'phone': '+254712345002'
            },
            {
                'username': 'officer_soe',
                'first_name': 'John',
                'last_name': 'Mwangi',
                'email': 'john.mwangi@mu.ac.ke',
                'officer_id': 'OFF003',
                'department': 'SOE',
                'phone': '+254712345003'
            },
            {
                'username': 'officer_sob',
                'first_name': 'Grace',
                'last_name': 'Njeri',
                'email': 'grace.njeri@mu.ac.ke',
                'officer_id': 'OFF004',
                'department': 'SOB',
                'phone': '+254712345004'
            },
            {
                'username': 'officer_sos',
                'first_name': 'David',
                'last_name': 'Ochieng',
                'email': 'david.ochieng@mu.ac.ke',
                'officer_id': 'OFF005',
                'department': 'SOS',
                'phone': '+254712345005'
            },
        ]

        for data in officers_data:
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password='officer123',
                first_name=data['first_name'],
                last_name=data['last_name']
            )
            
            UserProfile.objects.create(
                user=user,
                user_type='officer',
                phone_number=data['phone']
            )
            
            ExamOfficer.objects.create(
                user=user,
                officer_id=data['officer_id'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                phone_number=data['phone'],
                department=data['department']
            )
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(officers_data)} exam officers'))

    def create_lecturers(self):
        """Create lecturers for different departments"""
        lecturers_data = [
            # Computer Science Lecturers
            {
                'username': 'lec_dr_kamau',
                'first_name': 'Dr. James',
                'last_name': 'Kamau',
                'email': 'james.kamau@mu.ac.ke',
                'lecturer_id': 'LEC001',
                'department': 'SOCS',
                'phone': '+254722345001'
            },
            {
                'username': 'lec_dr_wanjiru',
                'first_name': 'Dr. Anne',
                'last_name': 'Wanjiru',
                'email': 'anne.wanjiru@mu.ac.ke',
                'lecturer_id': 'LEC002',
                'department': 'SOCS',
                'phone': '+254722345002'
            },
            {
                'username': 'lec_prof_mwangi',
                'first_name': 'Prof. Peter',
                'last_name': 'Mwangi',
                'email': 'peter.mwangi@mu.ac.ke',
                'lecturer_id': 'LEC003',
                'department': 'SOCS',
                'phone': '+254722345003'
            },
            {
                'username': 'lec_dr_njeri',
                'first_name': 'Dr. Mary',
                'last_name': 'Njeri',
                'email': 'mary.njeri@mu.ac.ke',
                'lecturer_id': 'LEC004',
                'department': 'SOCS',
                'phone': '+254722345004'
            },
            # Engineering Lecturers
            {
                'username': 'lec_eng_ochieng',
                'first_name': 'Dr. David',
                'last_name': 'Ochieng',
                'email': 'david.ochieng.lec@mu.ac.ke',
                'lecturer_id': 'LEC005',
                'department': 'SOE',
                'phone': '+254722345005'
            },
            {
                'username': 'lec_eng_kimani',
                'first_name': 'Eng. Joseph',
                'last_name': 'Kimani',
                'email': 'joseph.kimani@mu.ac.ke',
                'lecturer_id': 'LEC006',
                'department': 'SOE',
                'phone': '+254722345006'
            },
            # Business Lecturers
            {
                'username': 'lec_biz_nyambura',
                'first_name': 'Dr. Jane',
                'last_name': 'Nyambura',
                'email': 'jane.nyambura@mu.ac.ke',
                'lecturer_id': 'LEC007',
                'department': 'SOB',
                'phone': '+254722345007'
            },
            {
                'username': 'lec_biz_otieno',
                'first_name': 'Prof. Michael',
                'last_name': 'Otieno',
                'email': 'michael.otieno@mu.ac.ke',
                'lecturer_id': 'LEC008',
                'department': 'SOB',
                'phone': '+254722345008'
            },
            # Science Lecturers
            {
                'username': 'lec_sci_kariuki',
                'first_name': 'Dr. Samuel',
                'last_name': 'Kariuki',
                'email': 'samuel.kariuki@mu.ac.ke',
                'lecturer_id': 'LEC009',
                'department': 'SOS',
                'phone': '+254722345009'
            },
            {
                'username': 'lec_sci_akinyi',
                'first_name': 'Dr. Rose',
                'last_name': 'Akinyi',
                'email': 'rose.akinyi@mu.ac.ke',
                'lecturer_id': 'LEC010',
                'department': 'SOS',
                'phone': '+254722345010'
            },
        ]

        for data in lecturers_data:
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password='lecturer123',
                first_name=data['first_name'],
                last_name=data['last_name']
            )
            
            UserProfile.objects.create(
                user=user,
                user_type='lecturer',
                phone_number=data['phone']
            )
            
            Lecturer.objects.create(
                user=user,
                lecturer_id=data['lecturer_id'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                phone_number=data['phone'],
                department=data['department']
            )
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(lecturers_data)} lecturers'))

    def create_students(self):
        """Create students across different programs"""
        # Kenyan first names
        first_names = [
            'Njeri', 'Wanjiru', 'Kamau', 'Mwangi', 'Ochieng', 'Otieno', 
            'Akinyi', 'Adhiambo', 'Wambui', 'Nyambura', 'Kariuki', 'Kimani',
            'Njoroge', 'Githinji', 'Wafula', 'Juma', 'Kipchoge', 'Cheruiyot',
            'Mueni', 'Mutua', 'Kerubo', 'Nyaboke', 'Okoth', 'Anyango'
        ]
        
        # Kenyan last names
        last_names = [
            'Kamau', 'Wanjiru', 'Mwangi', 'Njoroge', 'Kariuki', 'Githinji',
            'Ochieng', 'Otieno', 'Odhiambo', 'Akinyi', 'Adhiambo', 'Awino',
            'Mutua', 'Mueni', 'Musyoka', 'Wafula', 'Simiyu', 'Juma',
            'Cheruiyot', 'Kipchoge', 'Ruto', 'Kerubo', 'Nyaboke', 'Moraa'
        ]

        programs = [
            ('BSC_CS', 'SOCS', 4),
            ('BSC_IT', 'SOCS', 4),
            ('BBA', 'SOB', 4),
            ('BENG_CE', 'SOE', 5),
            ('BENG_EE', 'SOE', 5),
            ('BSC_MATH', 'SOS', 4),
            ('BSC_PHYS', 'SOS', 4),
            ('BA_ECON', 'SOH', 4),
        ]

        students_created = 0
        current_year = datetime.now().year

        for program, school, max_years in programs:
            # Create 8-10 students per program
            for i in range(random.randint(8, 10)):
                year = random.randint(1, max_years)
                reg_num = f"MU/{program[:3]}/{current_year - year + 1}/{random.randint(1000, 9999)}"
                
                first_name = random.choice(first_names)
                last_name = random.choice(last_names)
                
                username = f"student_{reg_num.replace('/', '_').lower()}"
                email = f"{first_name.lower()}.{last_name.lower()}{i}@students.mu.ac.ke"
                
                try:
                    user = User.objects.create_user(
                        username=username,
                        email=email,
                        password='student123',
                        first_name=first_name,
                        last_name=last_name
                    )
                    
                    UserProfile.objects.create(
                        user=user,
                        user_type='student',
                        phone_number=f"+2547{random.randint(10000000, 99999999)}"
                    )
                    
                    Student.objects.create(
                        user=user,
                        registration_number=reg_num,
                        first_name=first_name,
                        last_name=last_name,
                        email=email,
                        phone_number=f"+2547{random.randint(10000000, 99999999)}",
                        school=school,
                        program=program,
                        year_of_study=str(year)
                    )
                    
                    students_created += 1
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'Skipped duplicate: {username}'))
                    continue
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {students_created} students'))

    def create_units(self):
        """Create units for different programs"""
        units_data = [
            # Computer Science Units
            {'code': 'CSC101', 'name': 'Introduction to Programming', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC102', 'name': 'Data Structures and Algorithms', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC201', 'name': 'Object-Oriented Programming', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC202', 'name': 'Database Management Systems', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC301', 'name': 'Software Engineering', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC302', 'name': 'Computer Networks', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC401', 'name': 'Artificial Intelligence', 'program': 'BSC_CS', 'school': 'SOCS'},
            {'code': 'CSC402', 'name': 'Machine Learning', 'program': 'BSC_CS', 'school': 'SOCS'},
            
            # Information Technology Units
            {'code': 'MIT101', 'name': 'Introduction to IT', 'program': 'BSC_IT', 'school': 'SOCS'},
            {'code': 'MIT102', 'name': 'Web Development', 'program': 'BSC_IT', 'school': 'SOCS'},
            {'code': 'MIT201', 'name': 'Network Administration', 'program': 'BSC_IT', 'school': 'SOCS'},
            {'code': 'MIT202', 'name': 'Cybersecurity Fundamentals', 'program': 'BSC_IT', 'school': 'SOCS'},
            {'code': 'MIT301', 'name': 'Cloud Computing', 'program': 'BSC_IT', 'school': 'SOCS'},
            {'code': 'MIT302', 'name': 'Mobile App Development', 'program': 'BSC_IT', 'school': 'SOCS'},
            
            # Business Administration Units
            {'code': 'BUS101', 'name': 'Principles of Management', 'program': 'BBA', 'school': 'SOB'},
            {'code': 'BUS102', 'name': 'Financial Accounting', 'program': 'BBA', 'school': 'SOB'},
            {'code': 'BUS201', 'name': 'Marketing Management', 'program': 'BBA', 'school': 'SOB'},
            {'code': 'BUS202', 'name': 'Human Resource Management', 'program': 'BBA', 'school': 'SOB'},
            {'code': 'BUS301', 'name': 'Strategic Management', 'program': 'BBA', 'school': 'SOB'},
            {'code': 'BUS302', 'name': 'Entrepreneurship', 'program': 'BBA', 'school': 'SOB'},
            
            # Engineering Units (Civil)
            {'code': 'CIV101', 'name': 'Engineering Mathematics I', 'program': 'BENG_CE', 'school': 'SOE'},
            {'code': 'CIV102', 'name': 'Engineering Drawing', 'program': 'BENG_CE', 'school': 'SOE'},
            {'code': 'CIV201', 'name': 'Structural Analysis', 'program': 'BENG_CE', 'school': 'SOE'},
            {'code': 'CIV202', 'name': 'Fluid Mechanics', 'program': 'BENG_CE', 'school': 'SOE'},
            {'code': 'CIV301', 'name': 'Geotechnical Engineering', 'program': 'BENG_CE', 'school': 'SOE'},
            {'code': 'CIV302', 'name': 'Transportation Engineering', 'program': 'BENG_CE', 'school': 'SOE'},
            
            # Engineering Units (Electrical)
            {'code': 'ELE101', 'name': 'Circuit Theory', 'program': 'BENG_EE', 'school': 'SOE'},
            {'code': 'ELE102', 'name': 'Digital Electronics', 'program': 'BENG_EE', 'school': 'SOE'},
            {'code': 'ELE201', 'name': 'Power Systems', 'program': 'BENG_EE', 'school': 'SOE'},
            {'code': 'ELE202', 'name': 'Control Systems', 'program': 'BENG_EE', 'school': 'SOE'},
            {'code': 'ELE301', 'name': 'Renewable Energy', 'program': 'BENG_EE', 'school': 'SOE'},
            {'code': 'ELE302', 'name': 'Electrical Machines', 'program': 'BENG_EE', 'school': 'SOE'},
            
            # Mathematics Units
            {'code': 'MAT101', 'name': 'Calculus I', 'program': 'BSC_MATH', 'school': 'SOS'},
            {'code': 'MAT102', 'name': 'Linear Algebra', 'program': 'BSC_MATH', 'school': 'SOS'},
            {'code': 'MAT201', 'name': 'Differential Equations', 'program': 'BSC_MATH', 'school': 'SOS'},
            {'code': 'MAT202', 'name': 'Abstract Algebra', 'program': 'BSC_MATH', 'school': 'SOS'},
            {'code': 'MAT301', 'name': 'Real Analysis', 'program': 'BSC_MATH', 'school': 'SOS'},
            {'code': 'MAT302', 'name': 'Numerical Methods', 'program': 'BSC_MATH', 'school': 'SOS'},
            
            # Physics Units
            {'code': 'PHY101', 'name': 'Mechanics', 'program': 'BSC_PHYS', 'school': 'SOS'},
            {'code': 'PHY102', 'name': 'Electricity and Magnetism', 'program': 'BSC_PHYS', 'school': 'SOS'},
            {'code': 'PHY201', 'name': 'Thermodynamics', 'program': 'BSC_PHYS', 'school': 'SOS'},
            {'code': 'PHY202', 'name': 'Quantum Mechanics', 'program': 'BSC_PHYS', 'school': 'SOS'},
            
            # Economics Units
            {'code': 'ECO101', 'name': 'Microeconomics', 'program': 'BA_ECON', 'school': 'SOH'},
            {'code': 'ECO102', 'name': 'Macroeconomics', 'program': 'BA_ECON', 'school': 'SOH'},
            {'code': 'ECO201', 'name': 'Econometrics', 'program': 'BA_ECON', 'school': 'SOH'},
            {'code': 'ECO202', 'name': 'Development Economics', 'program': 'BA_ECON', 'school': 'SOH'},
        ]

        for unit_data in units_data:
            Unit.objects.create(
                unit_code=unit_data['code'],
                unit_name=unit_data['name'],
                program=unit_data['program'],
                school=unit_data['school']
            )
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(units_data)} units'))

    def create_unit_assignments(self):
        """Assign units to lecturers"""
        lecturers = Lecturer.objects.all()
        units = Unit.objects.all()
        
        assignments_created = 0
        
        for lecturer in lecturers:
            # Get units for this lecturer's department
            department_units = units.filter(school=lecturer.department)
            
            # Assign 3-5 units per lecturer
            num_units = random.randint(3, min(5, department_units.count()))
            selected_units = random.sample(list(department_units), num_units)
            
            for unit in selected_units:
                # Determine year based on unit code
                unit_code_num = int(''.join(filter(str.isdigit, unit.unit_code)))
                if unit_code_num < 200:
                    year = '1'
                elif unit_code_num < 300:
                    year = '2'
                elif unit_code_num < 400:
                    year = '3'
                else:
                    year = '4'
                
                semester = '1' if unit_code_num % 2 == 1 else '2'
                
                try:
                    UnitAssignment.objects.create(
                        lecturer=lecturer,
                        unit_code=unit.unit_code,
                        unit_name=unit.unit_name,
                        program=unit.program,
                        year_taken=year,
                        semester=semester,
                        active=True
                    )
                    assignments_created += 1
                except Exception:
                    continue
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {assignments_created} unit assignments'))

    def create_exam_applications(self):
        """Create sample exam applications"""
        students = Student.objects.all()
        units = Unit.objects.all()
        officers = ExamOfficer.objects.all()
        lecturers = Lecturer.objects.all()
        
        exam_types = ['resit', 'retake', 'special']
        reasons = ['compassion', 'medical', 'financial']
        statuses = [
            'submitted', 'under_review', 'approved', 'rejected',
            'exam_received', 'marking_complete', 'submitted_to_officer'
        ]
        
        applications_created = 0
        
        # Create 30-50 applications
        for _ in range(random.randint(30, 50)):
            student = random.choice(students)
            
            # Get units for student's program
            student_units = units.filter(program=student.program)
            if not student_units.exists():
                continue
            
            unit = random.choice(student_units)
            
            # Assign officer from same department
            officer = officers.filter(department=student.school).first()
            if not officer:
                officer = random.choice(officers)
            
            # Get lecturer teaching this unit
            assignment = UnitAssignment.objects.filter(unit_code=unit.unit_code).first()
            lecturer = assignment.lecturer if assignment else random.choice(lecturers)
            
            # Random dates in the past 3 months
            days_ago = random.randint(1, 90)
            submitted_date = timezone.now() - timedelta(days=days_ago)
            
            try:
                ExamApplication.objects.create(
                    student=student,
                    unit=unit,
                    exam_officer=officer,
                    year_of_study=student.year_of_study,
                    exam_type=random.choice(exam_types),
                    unit_name=unit.unit_name,
                    unit_code=unit.unit_code,
                    year_taken=str(random.randint(1, int(student.year_of_study))),
                    semester_taken=random.choice(['1', '2']),
                    supporting_document='documents/2024/sample_document.pdf',
                    reason=random.choice(reasons),
                    declaration_accepted=True,
                    status=random.choice(statuses),
                    auto_verified=random.choice([True, False]),
                    assigned_lecturer=lecturer,
                    submitted_at=submitted_date
                )
                applications_created += 1
            except Exception as e:
                continue
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {applications_created} exam applications'))

    def print_summary(self):
        """Print summary of created data"""
        self.stdout.write('\n' + '='*60)
        self.stdout.write(self.style.SUCCESS('DATA SEEDING SUMMARY'))
        self.stdout.write('='*60)
        
        summary = [
            ('Exam Officers', ExamOfficer.objects.count()),
            ('Lecturers', Lecturer.objects.count()),
            ('Students', Student.objects.count()),
            ('Units', Unit.objects.count()),
            ('Unit Assignments', UnitAssignment.objects.count()),
            ('Exam Applications', ExamApplication.objects.count()),
            ('Notifications', Notification.objects.count()),
        ]
        
        for label, count in summary:
            self.stdout.write(f'{label:.<40} {count:>5}')
        
        self.stdout.write('='*60)
        
        # Print login credentials
        self.stdout.write('\n' + self.style.SUCCESS('SAMPLE LOGIN CREDENTIALS:'))
        self.stdout.write('-'*60)
        
        self.stdout.write('\nExam Officer:')
        self.stdout.write('  Username: officer_general')
        self.stdout.write('  Password: officer123')
        
        self.stdout.write('\nLecturer:')
        self.stdout.write('  Username: lec_dr_kamau')
        self.stdout.write('  Password: lecturer123')
        
        student = Student.objects.first()
        if student:
            self.stdout.write('\nStudent:')
            self.stdout.write(f'  Username: {student.user.username}')
            self.stdout.write('  Password: student123')
            self.stdout.write(f'  Reg No: {student.registration_number}')
        
        self.stdout.write('\n' + '='*60 + '\n')