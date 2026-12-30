from processors.base_order import BaseOrder


class ExpressOrder(BaseOrder):

    def prepare_package(self, order):

        print("Preparing priority package...")


    def ship_order(self, order):

        print("Shipping through express courier...")
