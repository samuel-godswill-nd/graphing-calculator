#!/usr/bin/env python3

import re
from typing import Optional, Union

# Includes operators and their precedence (lower = higher precedence)
operators = {
    '(': 1,
    ')': 1,
    '^': 2,
    '*': 3,
    '/': 3,
    '+': 4,
    '-': 4
}

class EquationNode:
    def __init__(self, val: Union[str, float]=0, left: Optional[EquationNode]=None, right: Optional[EquationNode]=None):
        self.val = val
        self.left = left
        self.right = right
    
    # 3 possible node types:
        # Plain number (float)
        # Variable (string, leaf node)
        # Operation (string, internal node)
    @property
    def node_type(self) -> str:
        if isinstance(self.val, str):
            # Check if leaf node or internal node
            if self.left == None and self.right == None:
                return 'var' # Variable
            else:
                return 'op' # Operation
        else:
            return 'num' # Number

    def eval(self, variables: dict[str, float]) -> float:
        match self.node_type:
            case 'num':
                return self.val
            case 'var':
                if self.val in variables:
                    return variables[self.val]
                else:
                    raise NameError(f'{self.val} is undefined') 
            case 'op':
                left_val = self.left.eval(variables)
                right_val = self.right.eval(variables)

        # Different possible operations
        match self.val:
            case '+':
                return left_val + right_val
            case '-':
                return left_val - right_val
            case '*':
                return left_val * right_val
            case '/':
                return left_val / right_val
            case '^':
                return left_val ** right_val
            case _:
                raise ValueError(f'{self.val} is not a recognized operation')
     
    def __str__(self):
        return f'EqNode({self.val})'

    def __eq__(self, other: EquationNode) -> bool:
        try:
            if self.val != other.val:
                return False

            if self.left or other.left:
                if not (self.left and other.left):
                    return False
            
            if self.right or other.right:
                if not (self.right and other.right):
                    return False

            return self.left == other.left and self.right == other.right
        except AttributeError: # other is not an EquationNode
            return False

class EquationTree:
    def __init__(self, root: Optional[EquationNode]=None):
        self.root = root

    @staticmethod
    def from_string(string: str) -> EquationTree:
        # Remove spaces
        string = string.replace(' ', '')
        # Catch any invalid symbols
        if invalid := re.search(r'([^A-Za-z\d()+*/^-])', string):
            raise ValueError(f'Unrecognized character: {invalid[0]}')
        # Replace negative signs with minus i.e. 3*-x -> 3*(0-x)
        # - This is because EqTree only supports binary operations
        string = re.sub(r'([+*/^-]\(*)-([A-Za-z]|(?:\d|\.)+)', r'\1(0-\2)', string)
        # Groups into tokens and removes empty strings
        tokens = [x for x in re.split(r'((?:\d|\.)+|[+*/^-]|[A-Za-z])', string) if len(x) > 0]
        
        output = []
        op_stack = []
        # print(tokens)

        def add_operator(op: str) -> None:
            if len(output) < 2:
                raise ValueError
            right = output.pop()
            left = output.pop()
            output.append(EquationNode(op, left, right))

        while len(tokens) > 0:
            token = tokens.pop(0)
            # Determines type of token (num/var or operator)
            try:
                value = int(token)
                num_or_variable = True
            except ValueError:
                value = token
                num_or_variable = not value in operators.keys()

            if num_or_variable:
                output.append(EquationNode(value))
            else:
                # Adds all the operations between the two parentheses
                if value == ')':
                    while len(op_stack) > 0 and op_stack[-1] != '(':
                        add_operator(op_stack.pop()) 
                    if op_stack[-1] == '(':
                        op_stack.pop()
                    else: # Mismatched parentheses
                        raise ValueError
                    continue

                while len(op_stack) > 0 and op_stack[-1] != '(' and operators[op_stack[-1]] <= operators[value]:
                    add_operator(op_stack.pop())
                op_stack.append(value)

            # print('-', output, op_stack)
        
        for op in reversed(op_stack):
            add_operator(op)

        # print(output)
        return EquationTree(output[0])
        
    def eval(self, variables: dict[str, float]={}) -> float:
        return self.root.eval(variables)

    def __eq__(self, other: EquationTree) -> bool:
        return self.root == other.root

if __name__ == '__main__':
    # EquationTree.from_string('(A + B) * (C - D) * -E')
    pass
