wait wind 'Please call Sachin .........' nowa
return

close all
clea all
clea

wait wind 'Backup of TELEPHONE DIRECTORY. (NEW LOCATION)' nowa

yn='N'
@ 5,5 say 'Are you sure ? '
@ 5,20 get yn
read
@ 5,0 to 5,60 ' '

if upper(yn)<>'Y'
	wait wind 'Backup not done.' nowa
	return
endif

!del c:\backup\tele*.zip

*****!c:\pkzip c:\backup\tele *.*
!c:\pkzip c:\backup\tele c:\tele\*.*
*****!c:\pkzip c:\backup\tele c:\sachin\office\tele\*.*

clea
*!dir c:\backup\*.*
*clea

wait wind 'TELEPHONE DIRECTORY : Backup successfully completed.' nowa
close all
clea all
*clea
