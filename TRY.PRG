function opcopono


*if opcopono()='Y'
*	* means proceed forward
*else
*	close all
*	set sysmenu on
*	set escape on
*	clea read
*	return
*endif




dt=date()
tm=time()
factor_1=110
indicate='N'
input1='                          '

defi wind ahdh_win from 16,5 to 22,73 color g/n



*°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°° START : Getting the first part.
abc=alltrim(str(val(substr(tm,5,1)+substr(tm,8,1))+factor_1))
*°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°° END : Getting the first part.



*§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§ START : Getting the second part.
nnn1=val(substr(m.tm,7,2))*dow(m.dt)
*?nnn1
ccc1='s'+'y'+'m'+'b'
ccc1=upper(ccc1+alltrim(str(nnn1)))
*§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§§ END : Getting the second part.



*ÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎ START : Inputing data.
acti wind ahdh_win
@ 1,5 say dtoc(m.dt)+'  '+m.tm+'  '+cdow(dt)
@ 3,5 get input1 picture 'NNNNNNNNNNNNNNN'
read

*input2=alltrim(str(input1))
input2=upper(alltrim(input1))
*ÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎÎ END : Inputing data.



*/////////////////////////////////////////// START : Checking first part.
*?abc
*wait

if abc $ input2
	??chr(7)
	indicate='Y'
endif
*///////////////////////////////////////////// END : Checking first part.



* START : Checking second part.
*?ccc1
*wait

if ccc1 $ input2
	??chr(7)
	indicate='Y'
endif
* END : Checking second part.



if indicate='Y' .and. dt<ctod('01-09-2015')
	*wait wind ' ' timeout 0.1
	*wait wind 'Yes' nowa
else
	*wait wind '' timeout 0.1
	*wait wind 'No' nowa
endif

deac wind ahdh_win
rele wind ahdh_win

return indicate
