wait wind 'Sachin : please "RENEW" this tele software......' nowa


CLOSE ALL
SET DATE ITALIAN
set century on
SET TALK OFF
SET CLOCK ON

if date()>ctod('25-03-2022')
	quit
endif

***************************** START : Find out true or not.
f_1='c:\crd.txt'
r1=file(f_1)
if r1=.F.
	quit
endif
******************************* END : Find out true or not.

set century on
set  escape off
set talk off
close all
clea all
rele all

wait 'Press any key to continue.........' timeout 2 to sss

clea

if upper(sss)='L'

	do telemain.mpr

	do while .t.
		o=prompt()
		
		if upper(o)='QUIT'
			exit
		endif
		
		*x=pad()

		*if empty(x)
			*x='INFORMATION'
		*endif
		
		ACTIVATE MENU _MSYSMENU PAD CONTACT
		*&X
	enddo
else

	wait wind 'You are not the authorised person.' nowa

endif

close all
clea all
rele all

wait wind 'Press any key to QUIT........' nowait

wait '' to x timeout 2
if upper(x)='F'
		?chr(7)
		clea
	else
		quit
endif

set escape on
