def time_strings(hours,minutes,time_format):
    st_hours = ''
    st_mins = ''
    st_time_format = ''

    if time_format == 24:
        st_hours = str(hours)
        st_mins = str(minutes)
    else:
        if hours >= 12:
            st_mins = str(minutes) + 'pm'
        else:
            st_mins = str(minutes) + 'am'
        st_hours = str(hours - 12)
    return 
print(time_strings(15,38,24))
