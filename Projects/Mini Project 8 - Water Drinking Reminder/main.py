import time
from plyer import notification

def water_reminder(interval_minutes):
    interval_seconds = interval_minutes * 60

    print('Water drinking reminder started!')
    print(f'You will get reminded every {interval_minutes} minutes.')
    
    
    while True:
        time.sleep(interval_seconds)

        notification.notify(
            title = 'Water Reminder for Pushkar',
            message = 'Time to drink Water!',
            timeout = 10
        )

water_reminder(30)

