import array as arr

def numjs(pujp,mintimejp):
    musicff=arr.array('f',[0.478,0.426,0.379,0.358,0.319,0.284,0.253,1])
    timecs=arr.array('i', [0,0,0,0,0,0,0,0])
    for i in range(0,8):
        musicff[i]=60000/pujp/mintimejp/musicff[i]/2
        if musicff[i]-int(musicff[i]) > 0.5:
            timecs[i]=int(musicff[i])+1
        else:
            timecs[i]=int(musicff[i])

    print(musicff)
    print(timecs)
    return timecs




def fileout1(timecs,c_h):
    c_code = '''void fs(unsigned int f,unsigned int f0)
{
    unsigned int i;
    if(f==1&&f0==6)
        for(i=0;i<norm[0]*4;i++)
        {
            sound = 1;
            C6();
            sound = 0;
            C6();
        }
    else if (f == 2&&f0==6)
        for (i = 0; i < norm[1]*4; i++)
        {
            sound = 1;
            D6();
            sound = 0;
            D6();
        }
    else if (f == 3&&f0==6)
        for (i = 0; i < norm[2]*4; i++)
        {
            sound = 1;
            E6();
            sound = 0;
            E6();
        }
    else if (f == 4&&f0==6)
        for (i = 0; i < norm[3]*4; i++)
        {
            sound = 1;
            F6();
            sound = 0;
            F6();
        }
    else if (f == 5&&f0==6)
        for (i = 0; i < norm[4]*4; i++)
        {
            sound = 1;
            G6();
            sound = 0;
            G6();
        }
    else if (f == 6&&f0==6)
        for (i = 0; i < norm[5]*4; i++)
        {
            sound = 1;
            A6();
            sound = 0;
            A6();
        }
    else if (f == 7&&f0==6)
        for (i = 0; i < norm[6]*4; i++)
        {
            sound = 1;
            B6();
            sound = 0;
            B6();
        }
    else if (f == 1 && f0 == 5)
        for (i = 0; i < norm[0]*2; i++)
        {
            sound = 1;
            C6();
            C6();
            sound = 0;
            C6();
            C6();
        }
    else if (f == 2 && f0 == 5)
        for (i = 0; i < norm[1]*2; i++)
        {
            sound = 1;
            D6();
            D6();
            sound = 0;
            D6();
            D6();
        }
    else if (f == 3 && f0 == 5)
        for (i = 0; i < norm[2]*2; i++)
        {
            sound = 1;
            E6();
            E6();
            sound = 0;
            E6();
            E6();
        }
    else if (f == 4 && f0 == 5)
        for (i = 0; i < norm[3]*2; i++)
        {
            sound = 1;
            F6();
            F6();
            sound = 0;
            F6();
            F6();
        }
    else if (f == 5 && f0 == 5)
        for (i = 0; i < norm[4]*2; i++)
        {
            sound = 1;
            G6();
            G6();
            sound = 0;
            G6();
            G6();
        }
    else if (f == 6 && f0 == 5)
        for (i = 0; i < norm[5]*2; i++)
        {
            sound = 1;
            A6();
            A6();
            sound = 0;
            A6();
            A6();
        }
    else if (f == 7 && f0 == 5)
        for (i = 0; i < norm[6]*2; i++)
        {
            sound = 1;
            B6();
            B6();
            sound = 0;
            B6();
            B6();
        }
    else if (f == 1 && f0 == 4)
        for (i = 0; i < norm[0]; i++)
        {
            sound = 1;
            C6();
            C6();
            C6();
            C6();
            sound = 0;
            C6();
            C6();
            C6();
            C6();
        }
    else if (f == 2 && f0 == 4)
        for (i = 0; i < norm[1]; i++)
        {
            sound = 1;
            D6();
            D6();
            D6();
            D6();
            sound = 0;
            D6();
            D6();
            D6();
            D6();
        }
    else if (f == 3 && f0 == 4)
        for (i = 0; i < norm[2]; i++)
        {
            sound = 1;
            E6();
            E6();
            E6();
            E6();
            sound = 0;
            E6();
            E6();
            E6();
            E6();
        }
    else if (f == 4 && f0 == 4)
        for (i = 0; i < norm[3]; i++)
        {
            sound = 1;
            F6();
            F6();
            F6();
            F6();
            sound = 0;
            F6();
            F6();
            F6();
            F6();
        }
    else if (f == 5 && f0 == 4)
        for (i = 0; i < norm[4]; i++)
        {
            sound = 1;
            G6();
            G6();
            G6();
            G6();
            sound = 0;
            G6();
            G6();
            G6();
            G6();
        }
    else if (f == 6 && f0 == 4)
        for (i = 0; i < norm[5]; i++)
        {
            sound = 1;
            A6();
            A6();
            A6();
            A6();
            sound = 0;
            A6();
            A6();
            A6();
            A6();
        }
    else if (f == 7 && f0 == 4)
        for (i = 0; i < norm[6]; i++)
        {
            sound = 1;
            B6();
            B6();
            B6();
            B6();
            sound = 0;
            B6();
            B6();
            B6();
            B6();
        }
    else if (f == 0)
        for (i = 0; i < norm[7]; i++)
            WU();
}
void QAQ(unsigned int m,unsigned int n)  
{
    unsigned int a, b;
    a = m / 10;               
    b = m % 10;           
    while (n--)
        fs(b, a);
    sound = 0;
    Delay2ms();
}'''
    p_code='''void C6(void)	//478us
{
	unsigned char data i;

	i = 217;
	while (--i);
}
void D6(void)	//426us
{
	unsigned char data i;

	i = 193;
	while (--i);
}
void E6(void)	//379us
{
	unsigned char data i;

	_nop_();
	i = 171;
	while (--i);
}
void F6(void)	//358us
{
	unsigned char data i;

	i = 162;
	while (--i);
}
void G6(void)	//319us
{
	unsigned char data i;

	i = 144;
	while (--i);
}
void A6(void)	//284us
{
	unsigned char data i;

	i = 128;
	while (--i);
}
void B6(void)	//253us
{
	unsigned char data i;

	_nop_();
	i = 113;
	while (--i);
}
void WU(void)	 //1ms
{
	unsigned char data i, j;

	_nop_();
	i = 2;
	j = 199;
	do
	{
		while (--j);
	} while (--i);
}
void Delay2ms(void)	//@11.0592MHz
{
	unsigned char data i, j;

	_nop_();
	_nop_();
	i = 22;
	j = 128;
	do
	{
		while (--j);
	} while (--i);
}'''
    with open('output.h', 'w',encoding='utf-8') as f:
        f.write("#ifndef OUTPUT_H\n#define OUTPUT_H\n\n")
        f.write("#include <")
        f.write(c_h)
        f.write(">\n")
        f.write("#include <intrins.h>\nsbit sound = P1 ^ 0;\n")
        f.write("unsigned int norm[8] = {")
        for t in timecs:
            f.write(f"{t},")
        f.write("};\n")
        f.write(p_code)
        f.write("\n\n")
        f.write(c_code )
        f.write("\n\n#endif // OUTPUT_H\n")






if __name__ == "__main__":
    timecs=numjs(120,16)
    fileout1(timecs,"reg52.h")