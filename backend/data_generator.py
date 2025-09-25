"""
Large Dataset Generator for Campus NeuroTwin
Generates realistic datasets with 10k-50k records for scalability testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import string
from faker import Faker

fake = Faker()

def generate_large_student_dataset(num_students=25000):
    """Generate large student dataset"""
    
    departments = ['Computer Science', 'Data Science', 'AI Engineering', 'Software Engineering', 'Cybersecurity']
    years = [1, 2, 3, 4]
    
    students = []
    for i in range(num_students):
        student = {
            'student_id': f'ST{i+1:06d}',
            'name': fake.name(),
            'email': f'student{i+1}@dsi.edu',
            'department': random.choice(departments),
            'year': random.choice(years),
            'phone': fake.phone_number(),
            'address': fake.address().replace('\n', ', '),
            'gpa': round(random.uniform(2.0, 4.0), 2),
            'credits_completed': random.randint(0, 120),
            'enrollment_date': fake.date_between(start_date='-4y', end_date='today').isoformat()
        }
        students.append(student)
    
    return pd.DataFrame(students)

def generate_large_faculty_dataset(num_faculty=500):
    """Generate large faculty dataset"""
    
    departments = ['Computer Science', 'Data Science', 'AI Engineering', 'Software Engineering', 'Cybersecurity']
    designations = ['Professor', 'Associate Professor', 'Assistant Professor', 'Lecturer']
    statuses = ['Active', 'On Leave', 'Sabbatical']
    
    faculty = []
    for i in range(num_faculty):
        faculty_member = {
            'faculty_id': f'FAC{i+1:04d}',
            'name': fake.name(),
            'department': random.choice(departments),
            'designation': random.choice(designations),
            'email': f'faculty{i+1}@dsi.edu',
            'phone': fake.phone_number(),
            'courses_teaching': random.randint(1, 5),
            'student_rating': round(random.uniform(3.5, 5.0), 1),
            'performance_score': random.randint(70, 100),
            'status': random.choice(statuses) if random.random() < 0.1 else 'Active',
            'join_date': fake.date_between(start_date='-20y', end_date='-1y').isoformat(),
            'specialization': fake.job(),
            'research_areas': fake.text(max_nb_chars=100),
            'office_location': f'{random.choice(departments[:3])} Building Room {random.randint(101, 450)}'
        }
        faculty.append(faculty_member)
    
    return pd.DataFrame(faculty)

def generate_large_timetable_dataset(num_courses=2000):
    """Generate large timetable dataset"""
    
    departments = ['Computer Science', 'Data Science', 'AI Engineering', 'Software Engineering', 'Cybersecurity']
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    times = ['08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00']
    
    courses = []
    for i in range(num_courses):
        course = {
            'course_id': f'CS{random.randint(100, 999)}',
            'course_name': fake.catch_phrase(),
            'instructor': fake.name(),
            'room': f'Room-{random.randint(101, 450)}',
            'day': random.choice(days),
            'time': random.choice(times),
            'duration': random.choice([60, 90, 120]),
            'enrolled_students': random.randint(15, 50),
            'department': random.choice(departments),
            'credits': random.choice([3, 4, 6]),
            'semester': random.choice(['Fall', 'Spring', 'Summer']),
            'year': random.randint(2023, 2024)
        }
        courses.append(course)
    
    return pd.DataFrame(courses)

def generate_large_attendance_dataset(num_records=100000):
    """Generate large attendance dataset"""
    
    course_ids = [f'CS{random.randint(100, 999)}' for _ in range(500)]
    student_ids = [f'ST{i+1:06d}' for i in range(25000)]
    statuses = ['Present', 'Absent', 'Late']
    
    attendance = []
    for i in range(num_records):
        record = {
            'student_id': random.choice(student_ids),
            'course_id': random.choice(course_ids),
            'date': fake.date_between(start_date='-1y', end_date='today').isoformat(),
            'status': random.choice(statuses),
            'timestamp': fake.time(),
            'location_verified': random.choice([True, False]),
            'method': random.choice(['manual', 'face_recognition', 'qr_code'])
        }
        attendance.append(record)
    
    return pd.DataFrame(attendance)

def generate_large_sensor_dataset(num_records=50000):
    """Generate large IoT sensor dataset"""
    
    sensor_ids = [f'SENS{i+1:03d}' for i in range(100)]
    locations = [
        'Garden-Block-A', 'Garden-Block-B', 'Lab-Building', 'Library', 'Cafeteria',
        'Sports-Complex', 'Dormitory-A', 'Dormitory-B', 'Parking-Lot', 'Main-Entrance'
    ]
    air_qualities = ['Good', 'Fair', 'Poor', 'Warning']
    
    sensors = []
    for i in range(num_records):
        record = {
            'timestamp': fake.date_time_between(start_date='-1y', end_date='now').isoformat(),
            'sensor_id': random.choice(sensor_ids),
            'location': random.choice(locations),
            'temperature': round(random.uniform(15, 35), 1),
            'humidity': random.randint(30, 90),
            'soil_moisture': random.randint(0, 100) if 'Garden' in random.choice(locations) else 0,
            'light_intensity': random.randint(200, 1000),
            'energy_usage': random.randint(50, 300),
            'water_usage': random.randint(5, 100),
            'air_quality': random.choice(air_qualities),
            'noise_level': random.randint(30, 80),
            'occupancy': random.randint(0, 100),
            'co2_level': random.randint(300, 1200)
        }
        sensors.append(record)
    
    return pd.DataFrame(sensors)

def generate_performance_optimized_data():
    """Generate optimized datasets for performance testing"""
    
    print("🚀 Generating large-scale datasets...")
    
    # Generate datasets
    students_df = generate_large_student_dataset(25000)
    faculty_df = generate_large_faculty_dataset(500)
    timetable_df = generate_large_timetable_dataset(2000)
    attendance_df = generate_large_attendance_dataset(100000)
    sensors_df = generate_large_sensor_dataset(50000)
    
    # Save to CSV files
    students_df.to_csv('../data/students_large.csv', index=False)
    faculty_df.to_csv('../data/faculty_large.csv', index=False)
    timetable_df.to_csv('../data/timetable_large.csv', index=False)
    attendance_df.to_csv('../data/attendance_large.csv', index=False)
    sensors_df.to_csv('../data/sensors_large.csv', index=False)
    
    print(f"✅ Generated datasets:")
    print(f"   📚 Students: {len(students_df):,} records")
    print(f"   👨‍🏫 Faculty: {len(faculty_df):,} records")
    print(f"   📅 Timetable: {len(timetable_df):,} records")
    print(f"   ✅ Attendance: {len(attendance_df):,} records")
    print(f"   🌡️ Sensors: {len(sensors_df):,} records")
    print(f"   📊 Total: {len(students_df) + len(faculty_df) + len(timetable_df) + len(attendance_df) + len(sensors_df):,} records")
    
    return {
        'students': students_df,
        'faculty': faculty_df,
        'timetable': timetable_df,
        'attendance': attendance_df,
        'sensors': sensors_df
    }

if __name__ == "__main__":
    # Install required packages
    # pip install faker
    
    datasets = generate_performance_optimized_data()
    print("🎉 Large-scale dataset generation complete!")
    print("📁 Files saved in ../data/ directory")
    print("🔧 Your Campus NeuroTwin can now handle enterprise-scale data!")
