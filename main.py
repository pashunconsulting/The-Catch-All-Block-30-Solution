line = 'Badminton, Ireland, silver, 5'
try:
  year = int (parts [0])
except IndexError:
    print ('Invalid line. Some information is missing')
    print ('In line:', line)
except ValueError:
    print ('Invalid line. The year and number of medals must be shown as numbers')
    print ('In line:', line)
except:
    print ('Failed to get the year')
    print ('In line:', line)
