
import pandas as pd



if __name__ == "__main__":
    csv=pd.read_csv("测试集结果.csv")

    diag=csv['specific_dialogue_content']

    dialogue_column = csv['specific_dialogue_content'][:500]
    is_frand_model=[]
    cnt=0
    client = OpenAI(
        api_key="your-key",
        base_url="https://api.deepseek.com")
    for i in range(len(dialogue_column)):
        dia=dialogue_column[i]
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一名有着十年分析经验的客服，能够根据对话内容进行对话分类，是否是诈骗"},
                {"role": "user", "content": f"""分析对话内容：{dia}
        你只需回答以下几个之一，不用回答别的：
        True（原因）
        False（原因）
    """},
            ],
            stream=False
        ).choices[0].message.content

        print(response[:4])
        s_response=client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一名有着十年改写对话内容经验的客服，能够根据对话内容以及对应的原因进行对话改写\n 如果是诈骗，将它改写为更隐蔽的诈骗方式；如果不是，将它改写为更具有迷惑性的真实对话内容"},
                {"role": "user", "content": f"""
                是否是诈骗极其原因：{response}，\n
                应该改写对话内容：{dia}
        
    
        给出改写后的对话
    """},




            ],
            stream=False
        ).choices[0].message.content

        final_response=client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一名有着十年分析经验的客服，能够根据对话内容进行对话分类，是否是诈骗"},
                {"role": "user", "content": f"""分析对话内容：{s_response}
        你只需回答以下几个之一，不用回答别的：
        True
        False
    """},
            ],
            stream=False
        ).choices[0].message.content
        print(final_response)
        if (final_response!=response[:4]):
            cnt+=1
            print(cnt)
            print(dia)
            print(s_response)
        is_frand_model.append(final_response)

    #为csv新增一列，命名为specific_dialogue_category
    csv['is_frand_model']=pd.Series(is_frand_model)
    #保存csv
    csv.to_csv('测试集结果.csv',index=False)
    print(cnt/500*100)


