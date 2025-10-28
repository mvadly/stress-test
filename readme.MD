# Create Virtual Environment
python -m venv .venv

# Mengaktifkan Virtual Environment
source .venv/bin/activate

# Install Dependencies
pip install -r requirements.txt

# Run Stress Test
locust -f locustfile.py --host=TARGET_HOST