

class OperaBas:
    #declaracion de propiedades
    num1=0
    num2=0
    res=0
    #declaracion del contrustuctor this

    def __int__(self,x,y,z):
     self.num=x
     self.num2=y
     #declaraion de clases

    def suma(self):
        self.res=self.num1+self.um2
        print("La suma es : {}".format(self.res))

        def resta(self):
           self.res=self.num1-self.um2
           print("La resta es: {}".format(self.res))

    def main():
       obj=OperaBas(4,6)
       obj.suma()

       if __name__ == "__main__":
          main()
