#include <iostream>
#include <cmath>

using namespace std;

int main(){
    //Salary

    cout << "What?";
    int in_put;
    cin >> in_put;

    if(in_put==1){
        double salary = 200000;
        double s_tax = 0.25;
        double c_tax = 0.12;
        double after_s_tax = salary *(1-s_tax);
        double after_c_tax = salary *(1-c_tax);
        cout << "After County Tax only:$" << after_c_tax << endl << "After State tax only:$" << after_s_tax << endl;
        cout << "After all taxes:$" <<  salary*(1-(s_tax+c_tax)) << endl;
        cout << "Each Month:$" << (salary*(1-(s_tax+c_tax)))/12;
    }else{
        //Compound Interest
        cout << "How much do you invest per year? $";
        double investment;
        cin >> investment;

        cout << "How long will it be in investment? ";
        double time;
        cin >> time;

        cout << "What is the compounding rate (on average) give as 0.x? ";
        double compound;
        cin >> compound;
        
        double result = investment * pow((1+compound),time);
        cout << "Your return: $" << result << endl;
    }

    

    return 0;
}