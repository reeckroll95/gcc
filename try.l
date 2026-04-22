%{
#include <stdio.h>

int chars=0, words=0, lines=0, tabs=0, spaces=0, numbers=0, sentences=0;
%}

%%

[0-9]+    { numbers++; chars+=yyleng; }

[ \t]+    {
             chars+=yyleng;
             for(int i=0;i<yyleng;i++)
                 (yytext[i]=='\t') ? tabs++ : spaces++;
          }

\n        { lines++; chars++; }

[.!?]     { sentences++; chars++; }

[a-zA-Z]+ { words++; chars+=yyleng; }

.         { chars++; }

%%

int main(){
    printf("Enter text (Ctrl+D to end):\n");
    yylex();

    printf("\nCharacters = %d\n", chars);
    printf("Words = %d\n", words);
    printf("Lines = %d\n", lines);
    printf("Tabs = %d\n", tabs);
    printf("Spaces = %d\n", spaces);
    printf("Numbers = %d\n", numbers);
    printf("Sentences = %d\n", sentences);

    return 0;
}

int yywrap(){ return 1; }





//commands to retur
flex try.l
cc lex.yy.c -ll
./a.out 