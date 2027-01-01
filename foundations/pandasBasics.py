import pandas as pd
import numpy as np



##################### employees_messy #####################
employees_messy = pd.read_csv('../data_set/employees_messy.csv')

clean_emp_df = employees_messy.copy()

# sorting employee_id
clean_emp_df = clean_emp_df.sort_values(by='employee_id', ascending=True).reset_index(drop=True)

# clean age column
clean_emp_df['age'] = clean_emp_df['age'].fillna( 
    clean_emp_df['age'].median()
    )

# Fixing inconsistent values
    # clean_emp_df['department'].unique()

clean_emp_df['department'] = clean_emp_df['department'].str.strip().str.capitalize()
clean_emp_df['department'] = clean_emp_df['department'].replace({  
"Hr" : 'HR'
}) 

# Fixing salary
clean_emp_df['salary_usd'] = clean_emp_df['salary_usd'].ffill()

# Fixing city
clean_emp_df['city'] = clean_emp_df['city'].bfill()

# Fixing rating
clean_emp_df['rating'] = clean_emp_df['rating'].ffill()

# Fixing remote
clean_emp_df['remote'].value_counts()
clean_emp_df['remote'] = clean_emp_df['remote'].replace({
    "Y" : "Yes",
    "N": "No"
     })


clean_emp_df['join_date'].sample(10)

s = clean_emp_df['join_date'].str.strip()

conditions = [
    s.str.match(r'^\d{1,2} [A-Za-z]+ \d{4}$', na=False),
    s.str.match(r'^\d{4}-\d{2}-\d{2}$', na=False),
    s.str.match(r'^\d{1,2}/\d{1,2}/\d{4}$', na=False)
]

choices = [
    'DD Month YYYY',
    'YYYY-MM-DD',
    'DD/MM/YYYY or MM/DD/YYYY'
]

clean_emp_df['date_format'] = np.select(
    conditions,
    choices,
    default= 'Other/missing'
)

clean_emp_df[clean_emp_df['date_format'] == 'DD Month YYYY']

clean_emp_df['join_date'] = pd.to_datetime(
    clean_emp_df['join_date'],
    format= 'mixed',
    errors= 'coerce'
)

clean_emp_df['join_date'] = clean_emp_df['join_date'].dt.strftime('%Y-%m-%d')

clean_emp_df['date_format'] = np.select(
    conditions,
    choices,
    default= 'Others/missing'
)


clean_emp_df.drop(columns='date_format')

clean_emp_df[clean_emp_df.isna().any(axis=1)]
 


##################### ORDERS MESSY #####################

orders_messy_df = pd.read_csv('../data_set/orders_messy.csv')

orders_clean_df = orders_messy_df.copy()


# formatting orders_date
date = orders_clean_df['order_date']

conditions = [
    date.str.match(r'^\d{1,2} [A-Za-z]+ \d{4}$', na=False),
    date.str.match(r'^\d{4}-\d{2}-\d{2}$', na=False),
    date.str.match(r'^\d{1,2}/\d{1,2}/\d{4}$', na=False)
]

choices = [
    'DD Month YYYY',
    'YYYY-MM-DD',
    'DD/MM/YYYY or MM/DD/YYYY'
]

orders_clean_df['order_date_format'] = np.select(
    conditions,
    choices,
    default= 'Others/missing'
) 

# orders_clean_df['order_date_format'].value_counts()
orders_clean_df['order_date'] = pd.to_datetime(
    orders_clean_df['order_date'],
    format='mixed',
    errors='coerce'
)
orders_clean_df['order_date'] = orders_clean_df['order_date'].dt.strftime('%Y-%m-%d')

orders_clean_df['order_date'] = pd.to_datetime(
    orders_clean_df['order_date'],
    format='%Y-%m-%d',
    errors='coerce'
)

orders_clean_df.drop(columns='order_date_format')
# Fixing inconsistent values

orders_clean_df['category'] = orders_clean_df['category'].str.strip().str.capitalize()


# orders_clean_df['quantity'] = 
orders_clean_df.loc[orders_clean_df['quantity'] < 0, 'quantity'] = orders_clean_df.loc[orders_clean_df['quantity'] < 0, 'quantity'].abs()


# sort by order_id
orders_clean_df = orders_clean_df.sort_values(by='order_id').reset_index(drop=True)

orders_clean_df[orders_clean_df.isnull().any(axis=1)]


# fixed discount

orders_clean_df['discount_pct'] = orders_clean_df['discount_pct'].fillna(0.00)

# Fixed total and convertrd to number
orders_clean_df['total'] = orders_clean_df['total'].str.strip().str.replace('$', '', regex=False)
orders_clean_df['total'] = pd.to_numeric(orders_clean_df['total'], errors='coerce')

# Fixed payment method
orders_clean_df['payment_method'] = orders_clean_df['payment_method'].ffill()

# Fixed payment status
orders_clean_df['status'] = orders_clean_df['status'].str.strip().str.capitalize()



orders_clean_df[orders_clean_df['payment_method'].isnull()]



##################### STUDENTS MESSY #####################

students_messy_df = pd.read_csv('../data_set/students_messy.csv')

clean_stu_df = students_messy_df.copy()

# Sorting and reseting index
clean_stu_df = clean_stu_df.sort_values(
    'student_id', ascending=True 
    ).set_index('student_id')


# Drop duplicate records

# it wont work since we have set the student_id as index
# clean_stu_df = clean_stu_df.drop_duplicates(subset=['student_id']) 

clean_stu_df = clean_stu_df[
    ~clean_stu_df.index.duplicated(keep='first')
]


# 
clean_stu_df['study_hours_per_week'] = clean_stu_df['study_hours_per_week'].ffill() 
clean_stu_df['attendance_pct'] = clean_stu_df['attendance_pct'].ffill() 
clean_stu_df['math'] = clean_stu_df['math'].ffill() 


clean_stu_df['tutoring'] = clean_stu_df['tutoring'].replace(
    {
        "Y": "Yes",
        "N": "No"
    })


##################### weather MESSY #####################

weather_messy_df = pd.read_csv('../data_set/weather_messy.csv')

clean_weather_df = weather_messy_df.copy()

# Sorting
clean_weather_df = clean_weather_df.sort_values('reading_id', ascending=True).reset_index(drop=True)


# Convert date format - YYYY-MM-DD
date = clean_weather_df['date'].str.strip()


conditions = [
    date.str.match(r'^\d{1,2} [A-Za-z]+ \d{4}$', na=False),
    date.str.match(r'^\d{4}-\d{2}-\d{2}$', na=False),
    date.str.match(r'^\d{1,2}/\d{1,2}/\d{4}$', na=False)
]

choices = [
    'DD Month YYYY',
    'YYYY-MM-DD',
    'DD/MM/YYYY or MM/DD/YYYY'
]

clean_weather_df['date_format'] = np.select(
    conditions,
    choices,
    default='Others/missing'
    )

clean_weather_df['date'] = pd.to_datetime(
    clean_weather_df['date'],
    format='mixed',
    errors='coerce'
    )

clean_weather_df['date'] = clean_weather_df['date'].dt.strftime('%Y-%m-%d')

clean_weather_df['date'] = pd.to_datetime(
    clean_weather_df['date'],
    format='%Y-%m-%d',
    errors='coerce'
    )

clean_weather_df = clean_weather_df.drop(columns='date_format')


# fixing inconsistent city values
clean_weather_df['city'] = clean_weather_df['city'].str.strip().str.capitalize()
clean_weather_df['condition'] = clean_weather_df['condition'].str.strip().str.capitalize()

# drop duplicate records
clean_weather_df = clean_weather_df.drop_duplicates(subset='reading_id', keep='first')

# fixing null values
clean_weather_df = clean_weather_df.ffill()