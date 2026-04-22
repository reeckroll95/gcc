%{
#include <stdio.h>
int yylex();
void yyerror(const char *s){ printf("Invalid Expression\n"); }
%}

%token NUMBER

%%
input: expr '\n' { printf("Valid Expression\n"); };

expr: expr '+' term
    | expr '-' term
    | term;

term: term '*' factor
    | term '/' factor
    | factor;

factor: '(' expr ')'
      | NUMBER;
%%

int main(){
    printf("Enter expression:\n");
    yyparse();
    return 0;
}


//commands to run
yacc -d expr.y
flex expr.l
cc lex.yy.c y.tab.c -o calc -ll
./calc