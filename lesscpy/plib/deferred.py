"""
.. module:: lesscpy.plib.deferred
    :synopsis: Deferred mixin call.

    Copyright (c)
    See LICENSE for details.
.. moduleauthor:: Johann T. Mariusson <jtm@robot.is>
"""

from .node import Node


class Deferred(Node):
    def __init__(self, mixin, args, lineno=0):
        """This node represents mixin calls. The calls
        to these mixins are deferred until the second
        parse cycle. lessc.js allows calls to mixins not
        yet defined or known.
        args:
            mixin (Mixin): Mixin object
            args (list): Call arguments
        """
        self.tokens = [mixin, args]
        self.lineno = lineno

    def parse(self, scope, error=False, depth=0):
        """Parse function. We search for mixins
        first within current scope then fallback
        to global scope. The special scope.deferred
        is used when local scope mixins are called
        within parent mixins.
        If nothing is found we fallback to block-mixin
        as lessc.js allows calls to blocks and mixins to
        be inter-changable.
        clx: This method is a HACK that stems from
        poor design elsewhere. I will fix it
        when I have more time.
        args:
            scope (Scope): Current scope
        returns:
            mixed
        """
        res = False
        ident, args = self.tokens
        ident.parse(scope)
        mixins = scope.mixins(ident.raw())

        if not mixins:
            ident.parse(None)
            mixins = scope.mixins(ident.raw())

        if depth > 64:
            raise SyntaxError(f"NameError `{ident.raw(True)}`")

        if not mixins:
            if scope.deferred:
                store = [t for t in scope.deferred.parsed[-1]]
                i = 0
                while scope.deferred.parsed[-1]:
                    scope.current = scope.deferred
                    ident.parse(scope)
                    mixins = scope.mixins(ident.raw())
                    scope.current = None
                    if mixins or i > 64:
                        break
                    scope.deferred.parsed[-1].pop()
                    i += 1
                scope.deferred.parsed[-1] = store

        if not mixins:
            # Fallback to blocks
            block = scope.blocks(ident.raw())
            if not block:
                ident.parse(None)
                block = scope.blocks(ident.raw())
            if block:
                scope.current = scope.real[-1] if scope.real else None
                res = block.copy_inner(scope)
                scope.current = None

        if mixins:
            res = self._call_mixins(ident, mixins, args, scope, depth)
        elif res:
            res = self._parse_result(res, scope, depth)

        if error and not res:
            raise SyntaxError(f"NameError `{ident.raw(True)}`")
        return res

    def _call_mixins(self, ident, mixins, args, scope, depth):
        variables = scope[-1]["__variables__"]
        caller_variables = variables.copy()
        for mixin in mixins:
            parameters = mixin.parameter_names()
            scope.current = scope.real[-1] if scope.real else None
            try:
                body = mixin.call(scope, args)
                if body:
                    for variable in mixin.vars:
                        if variable.name not in parameters:
                            scope.add_variable(variable)
                    scope.deferred = ident
                    before_body = variables.copy()
                    result = self._parse_result(body, scope, depth)
                    bindings = {
                        name: variables[name].value for name in parameters & variables.keys()
                    }
                    for name in variables.keys() - parameters:
                        variable = variables[name]
                        if variable is before_body.get(name):
                            continue
                        bound = variable.bind_parameters(bindings)
                        if bound is not variable:
                            bound.parse(scope)
                    return result
            finally:
                for name in parameters:
                    if name in caller_variables:
                        variables[name] = caller_variables[name]
                    else:
                        variables.pop(name, None)
        return False

    def _parse_result(self, res, scope, depth):
        store = [t for t in scope.deferred.parsed[-1]] if scope.deferred else False
        res = [
            p.parse(scope, depth=depth + 1) if isinstance(p, Deferred) else p.parse(scope)
            for p in res
            if p
        ]
        while any(t for t in res if isinstance(t, Deferred)):
            res = [p.parse(scope) for p in res if p]
        if store:
            scope.deferred.parsed[-1] = store
        return res

    def copy(self):
        """Returns self (used when Block objects are copy'd)
        returns:
            self
        """
        return self
