from langchain_community.document_loaders import WebBaseLoader
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

base_url = "http://localhost:11434"
model_name = 'qwen3:0.6b'

model = ChatOllama(
    base_url=base_url,
    model = model_name,
)

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)

parser = StrOutputParser()

url = 'https://www.amazon.in/Apple-MacBook-Laptop-18%E2%80%91core-20%E2%80%91core/dp/B0GR14RDPR/ref=sr_1_1?crid=AKDTA07OPLV6&dib=eyJ2IjoiMSJ9.hnp67Z9HRGTSvLl_OGYH_gVVdgGM38vOIMh1pxnpUKIlfJDryOn6UWxd9cbaIzazSIEmWWvtus0z6DCMZKzcgl0yHvmukYQS70z-yvh9e0Cc32yTcMDzjKLKYFbm654AtJLAtkGKDzsE72n8SzMCjJd4d4-3oK-523SG0pTmiC0u39M0JeML6gVXv3lZqxnTuVJ_TtYPQpzyIle4Quz1tSTRnGt5ooGHvQGwKBo8ob0.2rPn8btRo1NZxjDhZf7Qf0gcP3prS3sPvaYQ-eauVtg&dib_tag=se&keywords=macbook+pro+m5+pro&qid=1772798306&sprefix=macbook+pro+m5+pro%2Caps%2C397&sr=8-1'
loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model | parser

print(chain.invoke({'question':'What is the prodcut that we are talking about?', 'text':docs[0].page_content}))