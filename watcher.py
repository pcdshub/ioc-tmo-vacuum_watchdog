from smtplib import SMTP
import yaml
import time
import sys
from epics import caget
from datetime import datetime

DEBUG = False
# message sender
smtp = SMTP()
smtp.set_debuglevel(0)
sender = 'tmoopr@slac.stanford.edu'

try:
#    with open('pv_list_cvmi.yml') as f:
    with open('pv_list_config.yml') as f:
        # pvs to watch
        pvs = yaml.load(f, Loader=yaml.FullLoader)

    with open('contact_list.yml') as f:
        # people to contact
        addrs = yaml.load(f, Loader=yaml.FullLoader)
except Exception as e:
    print(f'There is an issue with the contact or pv list, exiting: {e}')
    sys.exit()

#print(f'starting watcher.  Sending errors to {addrs}.')

while True:
    run = caget('TMO:VACUUM:WATCHDOG:RUNNING.RVAL')

    while run:
        error_list = []
        # check all PVs
        for pv in pvs:
            name = str(pv['name'])
            state = caget(str(pv['pv']), as_string=True)
            des = str(pv['state'])
            if state != des:
                error_list.append(f'{name} is out of tol with state {state}')

        if error_list:
            print('We have errors! ', error_list, 'contacting list')

            if not DEBUG:
                msg = f'We have an issue with TMO Vacuum {error_list}'
                smtp.connect('psmail.pcdsn', 25)
                smtp.sendmail(sender, addrs, msg)
        else:
            date = datetime.now().strftime('%m/%d/%Y %H:%M')
            print(f'{date} - Everything OK')

        time.sleep(300)

        run = caget('TMO:VACUUM:WATCHDOG:RUNNING.RVAL')

    time.sleep(1)
