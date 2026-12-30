
def Embed(**kwargs):
    # TODO: Do more with this
    # TODO: Make sure this implementation is correct and doesn't cause any side effects
    def Embed_inner(cls):
        for var, value in kwargs.items():
            setattr(cls, var, value)
        return cls
    return Embed_inner


def SWF(**kwargs):
    raise NotImplementedError('SWF Tag')


def Bindable(**kwargs):
    raise NotImplementedError('Bindable Tag')
