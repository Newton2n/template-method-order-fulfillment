from processors.base_order import BaseOrder


class FragileOrder(BaseOrder):

    def prepare_package(self, order):

        print("Adding bubble wrap...")

        print("Adding fragile sticker...")

        print("Preparing protective packaging...")


    def ship_order(self, order):

        print("Shipping with careful handling...")
