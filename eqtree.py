#!/usr/bin/env python3

from typing import Optional, Union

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
        if isinstance(self.val, float):
            return 'num' # Plain number
        else:
            # Check if leaf node or internal node
            if self.left == None and self.right == None:
                return 'var' # Variable
            else:
                return 'op' # Operation

    def eval(self, variables: dict[str, float]) -> float:
        match self.node_type:
            case 'num':
                return self.val
            case 'var':
                if self.val in variables:
                    return variables[self.val]
                else:
                    raise TypeError 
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
                raise TypeError

class EquationTree:
    def __init__(self, root: Optional[EquationNode]=None):
        self.root = root

    def eval(self, variables: dict[str, float]={}) -> float:
        return self.root.eval(variables)
