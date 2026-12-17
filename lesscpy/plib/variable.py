"""
.. module:: lesscpy.plib.variable
    :synopsis: Variable declaration

    Copyright (c)
    See LICENSE for details.
.. moduleauthor:: Johann T. Mariusson <jtm@robot.is>
"""

from copy import copy

from lesscpy.lessc import utility

from .node import Node


def _bind_parameters(value, bindings):
    if isinstance(value, str) and value.startswith("@"):
        interpolated = value.startswith("@{")
        name = "@" + value[2:-1] if interpolated else value
        indirect = value.startswith("@@")
        if indirect:
            name = value[1:]
        if name in bindings:
            remaining = {key: arg for key, arg in bindings.items() if key != name}
            bound = _bind_parameters(bindings[name], remaining)
            if indirect:
                # Bind the name now, but let caller variables resolve later.
                key = next(utility.flatten(bound), None)
                if isinstance(key, str):
                    return _bind_parameters("@" + utility.destring(key), remaining)
                return value
            if interpolated and bound and isinstance(bound[0], str):
                return [utility.destring(bound[0]), *bound[1:]]
            return bound
    if isinstance(value, (list, tuple)):
        bound = [_bind_parameters(item, bindings) for item in value]
        if any(original is not item for original, item in zip(value, bound)):
            return type(value)(bound)
    if isinstance(value, Node):
        bound = _bind_parameters(value.tokens, bindings)
        if bound is not value.tokens:
            node = copy(value)
            node.tokens = bound
            return node
    return value


class Variable(Node):
    def parse(self, scope):
        """Parse function
        args:
            scope (Scope): Scope object
        returns:
            self
        """
        self.name, _, self.value = self.tokens
        if isinstance(self.name, tuple):
            if len(self.name) > 1:
                self.name, pad = self.name
                self.value.append(pad)
            else:
                self.name = self.name[0]
        scope.add_variable(self)
        return self

    def bind_parameters(self, bindings):
        """Bind mixin arguments while leaving the exported value unevaluated."""
        value = _bind_parameters(self.value, bindings)
        if value is self.value:
            return self
        return Variable([self.name, None, value], self.lineno)

    def copy(self):
        """Return a copy of self
        Returns:
            Variable object
        """
        return Variable([t for t in self.tokens])

    def fmt(self, fills):
        return ""
