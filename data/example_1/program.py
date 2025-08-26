def load_ticket_data():
    import xlrd
    import pandas as pd
    import numpy as np
    import re
    import warnings
    warnings.filterwarnings('ignore')
    df = pd.read_excel('assignments/assignment3/AnnArbor-TicketViolation-jan2020.xls', sheet_name='name')
    return df.head()
