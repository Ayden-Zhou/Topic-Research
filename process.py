import sortgs
import argparse

def main():
    parser = argparse.ArgumentParser(description='Search for papers on arXiv')
    parser.add_argument('--keywords', type=str, required=True, help='Keywords to search for')
    parser.add_argument('--startyear', type=int, required=True, help='Start year', default=2024)
    parser.add_argument('--endyear', type=int, required=True, help='End year')
    parser.add_argument('--nresults', type=int, required=True, help='Number of results', default=50)
    parser.add_argument('--sortby', type=str, required=True, help='Sort by', default='citperyear')
    parser.add_argument('--getabstract', type=bool, required=True, help='Get abstract', default=False)
    parser.add_argument('--outputfile', type=str, required=True, help='Output file')
    args = parser.parse_args()

    if not args.outputfile:
        args.outputfile = f"{args.keywords}_{args.startyear}_{args.endyear}.csv"

    sortgs.search(args.keywords, args.startyear, args.endyear, args.nresults, args.sortby, args.getabstract, args.outputfile)