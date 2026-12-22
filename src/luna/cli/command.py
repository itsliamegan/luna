from typing import Any, ClassVar

from luna.cli.runnable import Runnable
from luna.declarative import check_no_declarations, check_single_base


class Command(Runnable):
	_abstract: ClassVar[bool] = False

	def __init_subclass__(cls, *, abstract: bool = False, **keywords: Any):
		super().__init_subclass__(**keywords)
		cls._abstract = abstract
		check_single_base(cls, Command, ValueError)
		if abstract:
			check_no_declarations(cls, ValueError)
		else:
			cls.declare()
