{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "b7ba89f1",
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'src.download'",
     "output_type": "error",
     "traceback": [
      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
      "\u001b[31mModuleNotFoundError\u001b[39m                       Traceback (most recent call last)",
      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[2]\u001b[39m\u001b[32m, line 1\u001b[39m\n\u001b[32m----> \u001b[39m\u001b[32m1\u001b[39m \u001b[38;5;28;01mfrom\u001b[39;00m src.download.ipynb \u001b[38;5;28;01mimport\u001b[39;00m download_stock_data\n\u001b[32m      2\u001b[39m data = download_stock_data(\u001b[33m\"AAPL\"\u001b[39m)\n\u001b[32m      3\u001b[39m print(data.head())\n",
      "\u001b[31mModuleNotFoundError\u001b[39m: No module named 'src.download'"
     ]
    }
   ],
   "source": [
    "from src.download.ipynb import download_stock_data\n",
    "data = download_stock_data(\"AAPL\")\n",
    "print(data.head())"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "stock_analyzer",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
