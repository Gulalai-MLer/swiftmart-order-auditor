#Student ID : BC250447138
# ==========================================================================
# CS306 - Programming Using Python (Assignment No. 2 - Fall 2026)
# SwiftMart E-Commerce Order Log & Warehouse Fulfillment Auditor
# ==========================================================================

# Input Dataset — Raw Multi-Line Order Batch Log
raw_order_log = (
    "***ord-101 |  ali raza  | SKU201 | 2 | Rs.2500 | ali@swift.pk | EXPRESS***\n"
    "ord-102 | sara ahmed | SKU205 | 1 | Rs.8000 | sara@swift.pk | STANDARD\n"
    "ord-103 | usman tariq | SKU201 | 3 | Rs.2500 | usman@swift.pk | EXPRESS\n"
    "ord-104 | HINA MALIK | SKU209 | 1 | Rs.6200 | hina@swift.pk | CANCELLED\n"
    "ord-105 | bilal khan | SKU210 | 2 | Rs.3500 | bilal@swift.pk | STANDARD"
)

# ==========================================================================
# MODULE 1: RAW ORDER LOG CLEANING, VALIDATION & STRING ANALYTICS
# ==========================================================================
print("=" * 74)
print("SWIFTMART ORDER LOG & WAREHOUSE AUDITOR".center(74))
print('\tLog Source: "C:\\SwiftMart\\Logs\\daily_batch.txt"')
print("=" * 74)

# Splitting & Counting
raw_lines = raw_order_log.splitlines()
total_raw_lines = len(raw_lines)
express_count = raw_order_log.count("EXPRESS")

print(f"Total Raw Log Lines     : {total_raw_lines}")
print(f"Express Priority Orders : {express_count}\n")

# Table Header
print(
    f"{'Order ID'.ljust(10)}"
    f"{'Customer'.ljust(15)}"
    f"{'SKU'.ljust(9)}"
    f"{'Domain'.ljust(12)}"
    f"{'Priority'.ljust(11)}"
    f"{'Total (PKR)'.rjust(13)}"
)
print("-" * 70)

active_order_ids = []
line_totals = []
order_tuples = []
ordered_skus = []

for line in raw_lines:
    # Cleaning & Membership Filtering
    cleaned_line = line.strip().lstrip("*").rstrip("*")
    cleaned_line = cleaned_line.replace("Rs.", "PKR ")

    if "CANCELLED" in cleaned_line or "@" not in cleaned_line:
        continue

    # Parsing, Case Conversion & String Arrays
    fields = [field.strip() for field in cleaned_line.split("|")]
    order_id = fields[0].upper()
    customer_name = fields[1].title()
    sku = fields[2].upper()
    qty_str = fields[3]
    price_field = fields[4]
    email_lower = fields[5].lower()
    raw_status = fields[6].upper()
    display_priority = raw_status.lower().capitalize()

    # Locate "PKR " using .find() and slice numeric unit price
    pkr_index = price_field.find("PKR ")
    unit_price_str = price_field[pkr_index + 4:].strip()

    # Partition email
    email_user, at_symbol, email_domain = email_lower.partition("@")

    # String Type Validation & Built-in Functions
    prefix = order_id[:3]
    suffix = order_id[4:]

    is_valid_prefix = prefix.isalpha()
    is_valid_suffix = suffix.isdigit()
    is_valid_sku = sku.isalnum()
    is_valid_qty = qty_str.isdigit()
    is_valid_price = unit_price_str.isdigit()
    is_valid_id_checks = (
        len(order_id) == 7
        and ord(order_id[0]) == 79
        and max(prefix) == "R"
    )

    if (
        is_valid_prefix
        and is_valid_suffix
        and is_valid_sku
        and is_valid_qty
        and is_valid_price
        and is_valid_id_checks
    ):
        qty = int(qty_str)
        unit_price = float(unit_price_str)
        subtotal = qty * unit_price

        # Append to tracking lists
        active_order_ids.append(order_id)
        line_totals.append(subtotal)
        ordered_skus.append(sku)
        order_tuples.append(
            (order_id, customer_name, sku, qty, subtotal, raw_status)
        )

        # Print aligned row
        print(
            f"{order_id.ljust(10)}"
            f"{customer_name.ljust(15)}"
            f"{sku.ljust(9)}"
            f"{email_domain.ljust(12)}"
            f"{display_priority.ljust(11)}"
            f"{f'{subtotal:,.2f}'.rjust(13)}"
        )

print("\nProcessed Active Order IDs (sep.join): " + ", ".join(active_order_ids))
print("Audit Tag", "VALIDATED", f"Count={len(active_order_ids)}", sep=" | ")


# ==========================================================================
# MODULE 2: ORDER QUEUE PROCESSING & LIST ANALYTICS
# ==========================================================================
print("\n" + "=" * 74)
print("MODULE 2: ORDER QUEUE PROCESSING & LIST ANALYTICS".center(74))
print("=" * 74)

# Copying Lists & In-Place Mutability
original_backup_totals = line_totals.copy()

print(f"First Order Total (Index 0) Before Adjustment : PKR {line_totals[0]:,.2f}")
print(f"Last Order Total (Index -1)                   : PKR {line_totals[-1]:,.2f}")

# Deduct 500.0 PKR loyalty credit from line_totals[0]
line_totals[0] -= 500.0

# List Insertion Methods
line_totals.insert(1, 4500.0)
line_totals.extend([1200.0, 999.0])

# List Deletion Methods
line_totals.remove(999.0)
popped_order = line_totals.pop()
del line_totals[1]

print(f"Popped Counter Order Amount                   : PKR {popped_order:,.2f}")
print(f"Original Backup Totals (Unchanged via .copy()): {original_backup_totals}")
print(f"Adjusted Active Totals List                   : {line_totals}")

# List Comprehension, Sorting & Slicing
high_value_orders = [amt for amt in line_totals if amt >= 6000.0]
with_platform_fee = [round(amt * 1.05, 2) for amt in line_totals]

sorted_totals = line_totals.copy()
sorted_totals.sort(reverse=True)
top_two_orders = sorted_totals[:2]

print(f"High-Value Orders (>= 6,000 PKR)              : {high_value_orders}")
print(f"Top 2 Highest Orders (Sorted & Sliced)        : {top_two_orders}")
print(f"Total Adjusted Revenue (Active Orders)        : PKR {sum(line_totals):,.2f}")
print(f"Total Revenue (With 5% Platform Fee)          : PKR {sum(with_platform_fee):,.2f}")


# ==========================================================================
# MODULE 3: IMMUTABLE TUPLE RECORDS & SEQUENCE CONSISTENCY
# ==========================================================================
print("\n" + "=" * 74)
print("MODULE 3: IMMUTABLE TUPLE RECORDS & SEQUENCE CONSISTENCY".center(74))
print("=" * 74)

first_record = order_tuples[0]
print(f"First Tuple Record          : {first_record}")
print(f"Tuple Indexing [0] & [-1]   : ID={first_record[0]}, Status={first_record[-1]}")
print(f"Tuple Slicing [0:3]         : {first_record[0:3]}")

# Unpacking Tuples
oid, cname, csku, cqty, camt, cstat = first_record
print(f"Unpacked Record             : {cname} bought {cqty}x {csku} (PKR {camt:,.2f})")

# Tuple Changing (Immutability Workaround)
temp_list = list(order_tuples[0])
temp_list[5] = "DISPATCHED"
order_tuples[0] = tuple(temp_list)
first_record = order_tuples[0]

print(f"Updated First Tuple Status  : {order_tuples[0]}")

# Adding, Multiplying & Tuple Methods
statuses_batch_a = tuple(record[5] for record in order_tuples)
default_pending = ("PENDING",) * 2
all_statuses = statuses_batch_a + default_pending

print(f"Combined Status Tuple       : {all_statuses}")
print(f"Count of 'STANDARD'         : {all_statuses.count('STANDARD')}")
print(f"First Index of 'EXPRESS'    : {all_statuses.index('EXPRESS')}")

# Python Consistency Check
sample_str = active_order_ids[0]
print("Python Consistency Check (len, [-1], [:2]):")
print(f"  String -> len={len(sample_str)}, last='{sample_str[-1]}', slice[:2]='{sample_str[:2]}'")
print(f"  List   -> len={len(active_order_ids)}, last='{active_order_ids[-1]}', slice[:2]={active_order_ids[:2]}")
print(f"  Tuple  -> len={len(first_record)}, last='{first_record[-1]}', slice[:2]={first_record[:2]}")


# ==========================================================================
# MODULE 4: MULTI-WAREHOUSE RECONCILIATION & POWER OF SETS
# ==========================================================================
print("\n" + "=" * 74)
print("MODULE 4: MULTI-WAREHOUSE RECONCILIATION & POWER OF SETS".center(74))
print("=" * 74)

# Sets & Fine Points
discontinued_skus = set()
lahore_hub = {"SKU201", "SKU202", "SKU203", "SKU201"}
islamabad_hub = {"SKU202", "SKU204", "SKU205"}

# Adding & Removing Elements
lahore_hub.add("SKU206")
islamabad_hub.update(["SKU207", "SKU208"])
discontinued_skus.add("SKU208")

lahore_hub.remove("SKU203")
islamabad_hub.discard("SKU999")
islamabad_hub.discard("SKU208")

promo_set = {"PROMO10"}
popped_promo = promo_set.pop()
print(f"Popped Promo Code           : {popped_promo}")

# Deduplication ......
unique_ordered_skus = set(ordered_skus)
network_union = lahore_hub | islamabad_hub
dual_hub_intersection = lahore_hub & islamabad_hub
lahore_only_diff = lahore_hub - islamabad_hub
single_hub_sym_diff = lahore_hub ^ islamabad_hub

print(f"Lahore Hub Stock            : {sorted(lahore_hub)}")
print(f"Islamabad Hub Stock         : {sorted(islamabad_hub)}")
print(f"Unique Ordered SKUs (Set)   : {sorted(unique_ordered_skus)}")
print(f"Network Union (All Stock)   : {sorted(network_union)}")
print(f"Dual-Hub Intersection       : {sorted(dual_hub_intersection)}")
print(f"Lahore-Only Difference      : {sorted(lahore_only_diff)}")
print(f"Single-Hub Exclusive (^)    : {sorted(single_hub_sym_diff)}")

lahore_backup = lahore_hub.copy()
all_fulfillable = unique_ordered_skus.issubset(network_union)
is_superset = network_union.issuperset(unique_ordered_skus)
free_of_discontinued = unique_ordered_skus.isdisjoint(discontinued_skus)
backorder_needed = unique_ordered_skus - (lahore_hub | islamabad_hub)

print(f"All Orders Fulfillable?     : {all_fulfillable} (Superset: {is_superset})")
print(f"Free of Discontinued SKUs?  : {free_of_discontinued}")
print(f"Missing SKUs (Backorder)    : {backorder_needed}")


print("Iterating Over Unique Ordered SKUs for Dispatch Check:")
for item_sku in sorted(unique_ordered_skus):
    status_label = "IN STOCK" if item_sku in network_union else "BACKORDER REQUIRED"
    print(f"  * {item_sku} -> {status_label}")

print("=" * 74)
print("AUDIT COMPLETE - THANK YOU FOR USING SWIFTMART AUDITOR".center(74))
print("=" * 74)
