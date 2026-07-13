from langchain.tools import tool

from retrieval import search_pdf


@tool
def tax_pdf_search(
    query: str
) -> str:
    """
    Search the tax PDF knowledge base.

    Use this tool whenever you need
    information related to:

    - income tax
    - deductions
    - filing
    - tax regimes
    - exemptions
    - section 80C
    - tax laws
    """

    return search_pdf(query)


@tool
def tax_calculator(
    income: float,
    tax_rate: float
) -> str:
    """
    Calculate tax amount.
    """

    tax = income * tax_rate / 100

    return (
        f"Income={income}, "
        f"Tax Rate={tax_rate}% "
        f"Tax={tax}"
    )