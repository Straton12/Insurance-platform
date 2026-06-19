import pandas as pd
from django.core.management.base import BaseCommand
from myapp.models import ClaimRecord

class Command(BaseCommand):
    help = "Import Safaricom claims data from CSV into ClaimRecord model."

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            help='Path to the CSV file containing claims data',
            default='safaricom.csv'
        )

    def handle(self, *args, **options):
        file_path = options['file']
        self.stdout.write(self.style.NOTICE(f"📂 Reading data from {file_path}..."))

        # Step 1: Read CSV
        df = pd.read_csv(file_path, encoding='ISO-8859-1', low_memory=False)

        # Step 2: Clean column names
        df.columns = df.columns.str.strip()
        print("Cleaned columns:", df.columns.tolist())

        # Step 3: Convert date columns to Python date or None
        for col in ['CLAIM_PROV_DATE', 'DOB']:
            df[col] = pd.to_datetime(df[col], format='%d/%m/%Y', errors='coerce')
            df[col] = df[col].apply(lambda x: x.date() if pd.notnull(x) else None)

        # Step 4: Clean numeric columns
        df['AMOUNT'] = pd.to_numeric(df['AMOUNT'].astype(str).str.replace(',', '', regex=False).str.strip(), errors='coerce').fillna(0.0)
        df['QUANTITY'] = pd.to_numeric(df['QUANTITY'], errors='coerce').fillna(0).astype(int)

        # Optional: show first 10 invalid amounts
        invalid_amounts = df[df['AMOUNT'] == 0.0]
        if not invalid_amounts.empty:
            print("\n⚠ Found invalid AMOUNT values (set to 0.0):")
            print(invalid_amounts[['ADMIT_ID', 'AMOUNT']].head(10))

        # Step 5: Clear old data
        ClaimRecord.objects.all().delete()
        self.stdout.write(self.style.NOTICE("🗑 Cleared old data from ClaimRecord table."))

        # Step 6: Upload in batches of 1000 with progress display
        batch_size = 1000
        total_records = len(df)
        uploaded = 0

        while uploaded < total_records:
            batch_df = df.iloc[uploaded:uploaded + batch_size]

            records = []
            for _, row in batch_df.iterrows():
                records.append(
                    ClaimRecord(
                        admit_id=row.get('ADMIT_ID', ''),
                        icd10_code=row.get('ICD10_CODE', ''),
                        encounter=row.get('ENCOUNTER', ''),
                        service_code=row.get('CODE', ''),
                        quantity=row.get('QUANTITY', 0),
                        amount=row.get('AMOUNT', 0.0),
                        service_id=row.get('SERVICE_ID', ''),
                        benefit=row.get('BENEFIT_TYPE', ''),
                        benefit_desc=row.get('BENEFIT_DESC', ''),
                        claim_prov_date=row.get('CLAIM_PROV_DATE'),
                        claim_pod=row.get('CLAIM_POOL_NR', ''),
                        dob=row.get('DOB'),
                        gender=row.get('Gender', ''),
                        dependent_type=row.get('DependentType', ''),
                        ailment=row.get('Ailment', ''),
                        claim_me=row.get('CLAIM_MEMBER_NUMBER', ''),
                        claim_ce=row.get('CLAIM_CENTRAL_ID', ''),
                        claim_in_global=row.get('CLAIM_INVOICE_NR', ''),
                        claim_pa=row.get('GLOBAL_INVOICE_NR', ''),
                        claim_pr=row.get('CLAIM_PATIENT_FILE_NUMBER', ''),
                        prov_name=row.get('PROV_NAME', ''),
                        pol_id=row.get('POL_ID', ''),
                        pol_name=row.get('POL_NAME', ''),
                        cost_center=row.get('CostCentre', '')
                    )
                )

            ClaimRecord.objects.bulk_create(records, batch_size=batch_size)
            uploaded += len(records)
            self.stdout.write(self.style.NOTICE(f"📤 Uploaded {uploaded}/{total_records} records..."))

        # Step 7: Final total rows in DB
        final_total = ClaimRecord.objects.count()
        self.stdout.write(self.style.SUCCESS(f"✅ Upload complete. Total rows in ClaimRecord table: {final_total}"))
