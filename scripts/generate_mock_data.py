import pandas as pd
import random
import uuid
import os

def generate_mock_resources(num_records=100):
    providers = ['aws', 'gcp', 'azure']
    regions = ['us-east-1', 'us-west-2', 'eu-central-1', 'asia-northeast1']
    
    # Weights to create realistic scenarios (some running, some stopped/unattached)
    statuses = ['running', 'stopped', 'terminated', 'unattached']
    status_weights = [0.6, 0.2, 0.1, 0.1] 
    
    data = []
    for _ in range(num_records):
        provider = random.choice(providers)
        
        # Determine valid type for provider
        if provider == 'aws':
            r_type = random.choice(['ec2', 'ebs', 'rds'])
        elif provider == 'gcp':
            r_type = random.choice(['compute_engine', 'cloud_sql', 'persistent_disk'])
        else:
            r_type = random.choice(['virtual_machine', 'managed_disk'])
            
        status = random.choices(statuses, weights=status_weights)[0]
        
        # Adjust logic: EBS/disks can be unattached. Compute is stopped/running.
        if r_type in ['ebs', 'persistent_disk', 'managed_disk']:
            if status not in ['unattached', 'in-use']:
                status = random.choice(['unattached', 'in-use'])
        else:
            if status == 'unattached':
                status = 'stopped'
                
        cost = round(random.uniform(5.0, 500.0), 2)
        idle_days = 0
        
        # Give unattached/stopped things lower costs but still waste, and set idle days
        if status in ['stopped', 'unattached']:
            cost = round(random.uniform(1.0, 50.0), 2)
            idle_days = random.randint(0, 150) # V2 update: randomly unused between 0 and 150 days
            
        data.append({
            'cloud_provider': provider,
            'resource_type': r_type,
            'resource_id': f"{provider}-{r_type}-{str(uuid.uuid4())[:8]}",
            'region': random.choice(regions),
            'status': status,
            'cost_per_month': cost,
            'idle_days': idle_days,
            'metadata_json': '{"owner": "engineering", "environment": "dev"}'
        })
        
    df = pd.DataFrame(data)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/mock_resources.csv', index=False)
    print(f"Generated {num_records} mock resources at data/mock_resources.csv")

if __name__ == "__main__":
    generate_mock_resources(150)
