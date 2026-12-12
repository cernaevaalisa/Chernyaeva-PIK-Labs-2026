#include <iostream>
#include <vector>
#include <cmath>
#include <string>

class ASolver{
    public:
    virtual std::vector<double> compute() const=0;
    virtual ~ASolver() = default;
};
class BiQadraticSolver:public ASolver{
    void add_root(double t,std::vector<double>& lst)const{
    if (t==0)
        lst.push_back(0);
    else if (t>0){
        lst.push_back(sqrt(t));
        lst.push_back(-sqrt(t));
    }
    }
    public:
    BiQadraticSolver(double _a, double _b, double _c){
        a=_a;
        b=_b;
        c=_c;
    }
    virtual std::vector<double> compute( ) const{
        std::cout<<"Решаем уравнение "<<a<<"x^4 + "<<b<<"x^2 + "<<c<<" = 0\n";
        std::vector<double> all_roots;
    if (a==0){

    if (b==0)
        if (c==0)
            std::cout<<"бесконечное число решений"<<std::endl;
        else
            std::cout<<"нет решений"<<std::endl;
    else
        add_root(-c/b, all_roots);
    }
    else{
    double d=b*b-4*a*c;
    if (d<0)
        std::cout<<"Действительных корней нет"<<std::endl;
    else if (d==0)
        add_root(-b/(2*a), all_roots);
    else{
        add_root( (-b+sqrt(d))/(2*a), all_roots);
        add_root((-b - sqrt(d)) / (2 * a) , all_roots);
    }
    }
    return all_roots;
    }
    private:
        double a;
        double b;
        double c;
};
class DataManipulator{
    public:
    static double read_double(const std::string& p){
        while (true){
            std::string s;
            std::cout<<"Введите коэффициент "<<p<<": ";
            std::getline(std::cin, s);
            try{
                double x=std::stod(s);
                return x;
            }
            catch(const std::exception& e){
                std::cout<<"Ошибка, повторите ввод..."<<std::endl;
            }
        }
    }
    static void print_vector(const std::vector<double>& v){
        std::cout<<"[";
        for (int k=0; k<v.size(); k++){
            std::cout<<v[k];
            if( k<v.size()-1)std::cout<<", ";
        }
        std::cout<<"]\n";
    }
};
int main(){
     std::vector<double> q;
     q.push_back(DataManipulator::read_double("A"));
     q.push_back(DataManipulator::read_double("B"));
     q.push_back(DataManipulator::read_double("C"));
     if(q.size()!=3){
        std::cout<<"Не корректное число коэффициентов для биквадратного уравнения";
     }
     else{
     ASolver* ps=new BiQadraticSolver(q[0],q[1],q[2]);
     ASolver* ps2=new BiQadraticSolver(2*q[0], 2*q[1],2*q[2]);
     auto result=ps->compute();
     auto result2=ps2->compute();
    std::cout<<"Список действительных корней: ";
    DataManipulator::print_vector(result);
    std::cout<<"Список действительных корней(удвоеннные коэф.): ";
    DataManipulator::print_vector(result2);
    delete ps;
    delete ps2;
     }
    return 0;
}
