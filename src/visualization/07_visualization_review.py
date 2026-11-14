
# ============================================================
# BANKING & FINANCIAL ANALYTICS
# PHASE 4.8 - FINAL VISUALIZATION REVIEW
# ============================================================

import os


# ============================================================
# STEP 1: PROJECT DIRECTORY
# ============================================================

PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

FIGURES_DIR = os.path.join(
    PROJECT_DIR,
    "reports",
    "figures"
)


# ============================================================
# STEP 2: EXPECTED VISUALIZATION FILES
# ============================================================

expected_files = {

    "customers": [
        "01_customer_gender_distribution.png",
        "02_customer_gender_percentage.png",
        "03_customer_age_distribution.png",
        "04_age_group_distribution.png",
        "05_customer_segment_distribution.png",
        "06_customer_segment_percentage.png",
        "07_state_wise_customer_distribution.png",
        "08_top_10_cities_by_customer_count.png",
        "09_age_group_vs_gender.png",
        "10_age_group_vs_customer_segment.png",
        "11_year_wise_customer_joining_trend.png",
        "12_monthly_customer_joining_trend.png",
        "13_customer_analysis_dashboard.png"
    ],

    "accounts": [
        "01_account_type_distribution.png",
        "02_account_type_percentage.png",
        "03_account_status_distribution.png",
        "04_account_status_percentage.png",
        "05_account_balance_distribution.png",
        "06_account_balance_by_account_type.png",
        "07_average_balance_by_account_type.png",
        "08_account_status_vs_account_type.png",
        "09_branch_wise_account_distribution.png",
        "10_account_opening_year_trend.png",
        "11_monthly_account_opening_trend.png",
        "12_account_analysis_dashboard.png"
    ],

    "branches": [
        "01_region_wise_branch_distribution.png",
        "02_state_wise_branch_distribution.png",
        "03_top_cities_by_branch_count.png",
        "04_branch_type_distribution.png",
        "05_branch_type_percentage.png",
        "06_region_vs_branch_type.png",
        "07_state_wise_branch_distribution_by_region.png",
        "08_branch_distribution_city_region_heatmap.png",
        "09_branch_analysis_dashboard.png"
    ],

    "transactions": [
        "01_monthly_transaction_volume_trend.png",
        "02_monthly_transaction_amount_trend.png",
        "03_transaction_type_distribution.png",
        "04_transaction_type_percentage.png",
        "05_transaction_status_distribution.png",
        "06_transaction_status_percentage.png",
        "07_transaction_amount_distribution.png",
        "08_transaction_amount_by_type.png",
        "09_average_transaction_amount_by_type.png",
        "10_transaction_channel_distribution.png",
        "11_transaction_channel_percentage.png",
        "12_transaction_type_vs_status.png",
        "13_yearly_transaction_trend.png",
        "14_transaction_analysis_dashboard.png"
    ],

    "loans": [
        "01_loan_type_distribution.png",
        "02_loan_type_percentage.png",
        "03_loan_status_distribution.png",
        "04_loan_status_percentage.png",
        "05_loan_amount_distribution.png",
        "06_loan_amount_by_type.png",
        "07_average_loan_amount_by_type.png",
        "08_interest_rate_distribution.png",
        "09_interest_rate_by_type.png",
        "10_loan_tenure_distribution.png",
        "11_loan_type_vs_status.png",
        "12_branch_wise_loan_distribution.png",
        "13_yearly_loan_trend.png",
        "14_loan_analysis_dashboard.png"
    ],

    "cards": [
        "01_card_type_distribution.png",
        "02_card_type_percentage.png",
        "03_card_status_distribution.png",
        "04_card_status_percentage.png",
        "05_credit_limit_distribution.png",
        "06_credit_limit_by_card_type.png",
        "07_average_credit_limit_by_type.png",
        "08_card_network_distribution.png",
        "09_card_network_percentage.png",
        "10_card_type_vs_status.png",
        "11_branch_wise_card_distribution.png",
        "12_yearly_card_issuance_trend.png",
        "13_card_expiry_analysis.png",
        "14_card_analysis_dashboard.png"
    ]
}


# ============================================================
# STEP 3: VALIDATE EACH VISUALIZATION FOLDER
# ============================================================

total_expected = 0
total_found = 0
total_missing = 0
total_empty = 0

print("\n========== FINAL VISUALIZATION AUDIT ==========")

for folder, files in expected_files.items():

    folder_path = os.path.join(
        FIGURES_DIR,
        folder
    )

    print(f"\n========== {folder.upper()} ==========")

    if not os.path.exists(folder_path):

        print("Folder Not Found:", folder_path)

        total_expected += len(files)
        total_missing += len(files)

        continue

    folder_found = 0
    folder_missing = 0

    for filename in files:

        file_path = os.path.join(
            folder_path,
            filename
        )

        total_expected += 1

        if os.path.isfile(file_path):

            file_size = os.path.getsize(file_path)

            if file_size > 0:

                print("[FOUND]", filename)

                folder_found += 1
                total_found += 1

            else:

                print("[EMPTY]", filename)

                total_empty += 1

        else:

            print("[MISSING]", filename)

            folder_missing += 1
            total_missing += 1

    print("\nFolder Summary:")
    print("Expected Files:", len(files))
    print("Found Files:", folder_found)
    print("Missing Files:", folder_missing)


# ============================================================
# STEP 4: FINAL PROJECT SUMMARY
# ============================================================

print("\n========== OVERALL VISUALIZATION SUMMARY ==========")

print("Total Expected Files:", total_expected)
print("Successfully Found:", total_found)
print("Missing Files:", total_missing)
print("Empty Files:", total_empty)

if total_missing == 0 and total_empty == 0:

    print("\nALL EXPECTED VISUALIZATION FILES ARE PRESENT.")

else:

    print("\nVISUALIZATION REVIEW REQUIRED.")

print("\n========== VISUALIZATION AUDIT COMPLETED ==========")
