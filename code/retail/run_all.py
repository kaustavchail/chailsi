import subprocess, sys

scripts = ['generate_customers.py', 'generate_customer_address.py', 'generate_products.py', 'generate_product_category.py', 'generate_product_pricing.py', 'generate_suppliers.py', 'generate_warehouses.py', 'generate_inventory_stock.py', 'generate_inventory_movements.py', 'generate_stores.py', 'generate_store_inventory.py', 'generate_orders.py', 'generate_order_items.py', 'generate_payments.py', 'generate_shipments.py', 'generate_returns.py', 'generate_promotions.py', 'generate_product_promotions.py', 'generate_purchase_orders.py', 'generate_purchase_order_items.py', 'generate_invoice.py', 'generate_tax_details.py', 'generate_store_sales_daily.py', 'generate_cost_center.py', 'generate_sales_forecast.py']

for s in scripts:
    print('Running', s)
    subprocess.run([sys.executable, s], check=True)

print('ALL CSV FILES GENERATED')