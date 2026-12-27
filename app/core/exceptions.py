class SDMSException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class NotFoundException(SDMSException):
    pass


class ConflictException(SDMSException):
    pass


class ForbiddenException(SDMSException):
    pass


class BusinessRuleException(SDMSException):
    pass


