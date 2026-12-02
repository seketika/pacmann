
def determine_membership_tier(monthly_income, monthly_expense):
    thresholds = {
        "Platinum": (7000000, 5000000),
        "Gold": (10000000, 6000000),
        "Silver": (15000000, 8000000),
    }
    
    total_points = monthly_income - monthly_expense // 10
    
    # Hitung FPB antara total poin dan ambang batas untuk masing-masing tingkat keanggotaan
    tier = "Regular"  # Tingkat keanggotaan default
    
    for membership, (income_threshold, expense_threshold) in thresholds.items():
        if monthly_income >= income_threshold and monthly_expense >= expense_threshold:
            tier = membership
            break
    
    return tier

# Input penggunaan
monthly_income = 7000000
monthly_expense = 5000000

# Panggil fungsi untuk menentukan tingkat keanggotaan
membership_tier = determine_membership_tier(monthly_income, monthly_expense)

# Tampilkan hasil
print("Tingkat keanggotaan Anda:", membership_tier)
