import pandas as pd
import numpy as np

def test_concat_replacement():
    names_df = pd.DataFrame(
        {
            'Name':['철수', '영희', '영수', '영미'],
            'Age':[12, 13, 14, 15]
        },
        index = ['Canada', 'Canada', 'USA', 'USA']
    )
    
    # Test dictionary append replacement
    df1 = pd.concat([names_df, pd.DataFrame([{'Name':'명수', 'Age':1}])])
    assert len(df1) == 5
    assert df1.iloc[-1]['Name'] == '명수'
    
    # Test ignore_index
    df2 = pd.concat([names_df, pd.DataFrame([{'Name':'명수', 'Age':100}])], ignore_index=True)
    assert df2.index[0] == 0
    assert df2.index[-1] == 4
    
    # Test Series append replacement
    s = pd.Series({'Name': 'Zach', 'Age': 3}, name=len(names_df))
    df3 = pd.concat([names_df, s.to_frame().T])
    assert len(df3) == 5
    assert df3.iloc[-1]['Name'] == 'Zach'
    
    print("All Pandas 3.0 compatibility tests passed!")

if __name__ == "__main__":
    try:
        test_concat_replacement()
        # Test options
        pd.set_option('display.max_columns', None)
        print("Option setting successful!")
    except Exception as e:
        print(f"Test failed: {e}")
