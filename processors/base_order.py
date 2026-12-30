class BaseOrder:

    # TEMPLATE METHOD
    def process_order(self, order):

        print("\nStarting order processing...")

        self.validate_order(order)

        self.check_inventory(order)

        self.process_payment(order)

        self.prepare_package(order)

        self.ship_order(order)

        self.send_confirmation(order)

        print("Order processing completed!")

    # Common methods

    def validate_order(self, order):
        print("Validating order...")

    def check_inventory(self, order):
        print("Checking product inventory...")

    def process_payment(self, order):
        print("Processing payment...")

    def send_confirmation(self, order):
        print("Sending order confirmation...")

    # Steps that subclasses can customize

    def prepare_package(self, order):
        print("Preparing standard package...")

    def ship_order(self, order):
        print("Shipping through standard courier...")
