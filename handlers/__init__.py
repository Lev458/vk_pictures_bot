from .main_handlers import register_main


def get_labelers(bot):
    return [register_main(bot)]
