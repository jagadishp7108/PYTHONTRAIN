def event():
    day=str(input('Enter the day:'))
    attendees=int(input('No. of attendees:'))
    if ((day.upper) in ['MON','TUE','WED','THU']) and (attendees in range (700,1000)):
        print('Event is Successful')
    elif ((day.upper()) in ['FRI','SAT','SUN'] and (attendees > 1500)):
        print('Event is Successful')
    else:
        print('Event is Unsuccessful')

event()

