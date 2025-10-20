
import sys
import json
import pandas as pd
from data_processor import process_reel_data, calculate_engagement_statistics

if __name__ == "__main__":
    reels_json = sys.argv[1]
    reels = json.loads(reels_json)

    df = process_reel_data(reels)

    if df.empty:
        print(json.dumps({'statistics': {}, 'processed_data': []}))
    else:
        stats = calculate_engagement_statistics(df)
        processed_data = df.to_dict(orient='records')

        def custom_json_encoder(obj):
            from datetime import datetime, date
            from numpy import int64, float64
            if isinstance(obj, (datetime, date)):
                return obj.isoformat()
            if isinstance(obj, int64):
                return int(obj)
            if isinstance(obj, float64):
                return float(obj)
            if isinstance(obj, pd.Timestamp):
                return obj.isoformat()
            raise TypeError(f"Type {type(obj)} not serializable")

        stats_json_str = json.dumps(stats, default=custom_json_encoder)
        stats_serializable = json.loads(stats_json_str)

        processed_data_json_str = json.dumps(processed_data, default=custom_json_encoder)
        processed_data_serializable = json.loads(processed_data_json_str)

        print(json.dumps({
            'statistics': stats_serializable,
            'processed_data': processed_data_serializable
        }))
