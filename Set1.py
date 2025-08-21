import math

def savings(gross_pay, tax_rate, expenses):
    after_tax = math.floor(gross_pay*(1-tax_rate))
    net_pay = after_tax - expenses
    
    return net_pay

def material_waste(total_material, material_units, num_jobs, job_consumption):
    consumption = num_jobs *  job_consumption
    remaining = total_material - consumption

    return f"{remaining}{material_units}"
def interest(principal, rate, periods):
    interest_earned = principal*(rate*periods)
    total_amount = math.floor(principal + interest_earned)

    return total_amount

