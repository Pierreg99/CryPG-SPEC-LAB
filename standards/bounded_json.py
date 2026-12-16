"""Finite JSON values and bounded structure. No reference interpretation in data."""
import math

def finite_float(raw):
    value=float(raw)
    if not math.isfinite(value):
        raise ValueError("Nonfinite JSON number")
    return value

def check_json(value,max_depth=64,max_nodes=100000):
    stack=[(value,0)]
    count=0
    while stack:
        node,depth=stack.pop()
        count+=1
        if depth>max_depth or count>max_nodes:
            raise ValueError("JSON complexity limit")
        if isinstance(node,dict):
            if any(not isinstance(key,str) for key in node):
                raise ValueError("JSON keys must be strings")
            if len(node)+count+len(stack)>max_nodes:
                raise ValueError("JSON complexity limit")
            stack.extend((v,depth+1) for v in node.values())
        elif isinstance(node,list):
            if len(node)+count+len(stack)>max_nodes:
                raise ValueError("JSON complexity limit")
            stack.extend((v,depth+1) for v in node)
        elif isinstance(node,float):
            if not math.isfinite(node):
                raise ValueError("Nonfinite JSON number")
        elif node is not None and type(node) not in (str,int,bool):
            raise ValueError("Non-JSON value")
    return value
