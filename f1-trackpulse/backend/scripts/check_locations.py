"""
Quick script to check what location names FastF1 returns
"""
import fastf1

fastf1.Cache.enable_cache('cache')

# Check a recent year to see all location names
schedule = fastf1.get_event_schedule(2024)

print("Location names from FastF1 for 2024:")
print("=" * 60)
for idx, event in schedule.iterrows():
    if 'Testing' not in str(event['EventName']):
        print(f"{event['EventName']:40} | {event['Location']}")
