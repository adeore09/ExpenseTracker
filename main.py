import argparse
from commands.add import add_expense
from commands.delete import delete_expense
from commands.list import list_expenses
from commands.summary import show_summary

parser = argparse.ArgumentParser(description='Expense Tracker CLI')
subparsers = parser.add_subparsers(dest='command', help='sub-commands')

parser_add = subparsers.add_parser('add', help='add new expenses')
parser_add.add_argument('--category', required=True, type=str, help='expense category')
parser_add.add_argument('--description', required=True, type=str, help='expense description')
parser_add.add_argument('--amount', required=True, type=int, help='expense amount')

parser_list = subparsers.add_parser('list', help='list expenses')

parser_summary = subparsers.add_parser('summary', help='show expense summary')
parser_summary.add_argument('--month',type=int, choices=range(1,13),help="Month (1-12) to filter expenses")

parser_delete = subparsers.add_parser('delete', help='delete expenses')
parser_delete.add_argument('--id', required=True, type=int, help='ID of the expense to delete')

args = parser.parse_args()

match args.command:
    case 'add':
        add_expense(args.category, args.description, args.amount)
    case 'list':
        list_expenses()
    case 'summary':
        show_summary(args.month)
    case 'delete':
        delete_expense(args.id)
    case 'help':
        parser.print_help()

